#!/usr/bin/env python3
"""Catalog sync validator and summary tool.

Reads products.json and validates every entry against the catalog schema.
Reports missing required fields, invalid enum values, and produces a
sync-ready summary with breakdowns by status, collection, and provider.
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_CATALOG = str(REPO_ROOT / "catalog" / "products.json")
DEFAULT_SCHEMA = str(REPO_ROOT / "catalog" / "schema.json")


def load_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def validate_product(product: dict, schema: dict) -> list[str]:
    """Validate a single product against the JSON schema (lightweight).

    Returns a list of human-readable error strings.
    """
    errors: list[str] = []
    properties = schema.get("properties", {})
    required = schema.get("required", [])

    # Check required fields
    for field in required:
        if field not in product:
            errors.append(f"missing required field '{field}'")

    # Validate each present field against schema constraints
    for field, value in product.items():
        prop_schema = properties.get(field)
        if prop_schema is None:
            if schema.get("additionalProperties") is False:
                errors.append(f"unexpected field '{field}'")
            continue

        expected_type = prop_schema.get("type")
        # Type checking
        type_map = {
            "string": str,
            "number": (int, float),
            "boolean": bool,
            "array": list,
            "object": dict,
        }
        if expected_type and expected_type in type_map:
            py_type = type_map[expected_type]
            if not isinstance(value, py_type):
                errors.append(
                    f"field '{field}' should be {expected_type}, got {type(value).__name__}"
                )
                continue

        # Enum validation
        if "enum" in prop_schema and value not in prop_schema["enum"]:
            errors.append(
                f"field '{field}' value '{value}' not in allowed values {prop_schema['enum']}"
            )

        # Pattern validation (for strings)
        pattern = prop_schema.get("pattern")
        if pattern and isinstance(value, str):
            if not re.match(pattern, value):
                errors.append(f"field '{field}' value '{value}' does not match pattern '{pattern}'")

        # Minimum validation (for numbers)
        minimum = prop_schema.get("minimum")
        if minimum is not None and isinstance(value, (int, float)):
            if value < minimum:
                errors.append(f"field '{field}' value {value} is below minimum {minimum}")

    return errors


def generate_summary(products: list[dict], validation_results: list[dict]) -> dict:
    """Generate a sync-ready summary with breakdowns."""
    status_counter = Counter()
    collection_counter = Counter()
    provider_counter = Counter()
    valid_count = 0
    invalid_count = 0

    for product, result in zip(products, validation_results):
        if result["errors"]:
            invalid_count += 1
        else:
            valid_count += 1

        status_counter[product.get("status", "unknown")] += 1
        collection_counter[product.get("collection", "uncategorized")] += 1
        provider_counter[product.get("provider", "unknown")] += 1

    return {
        "total_products": len(products),
        "valid": valid_count,
        "invalid": invalid_count,
        "by_status": dict(status_counter.most_common()),
        "by_collection": dict(collection_counter.most_common()),
        "by_provider": dict(provider_counter.most_common()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate the product catalog against the schema and produce a sync-ready summary.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  %(prog)s\n"
            "  %(prog)s --catalog path/to/products.json --schema path/to/schema.json\n"
            "  %(prog)s --json\n"
        ),
    )
    parser.add_argument(
        "--catalog",
        type=str,
        default=DEFAULT_CATALOG,
        help=f"Path to products.json (default: {DEFAULT_CATALOG}).",
    )
    parser.add_argument(
        "--schema",
        type=str,
        default=DEFAULT_SCHEMA,
        help=f"Path to schema.json (default: {DEFAULT_SCHEMA}).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="output_json",
        help="Output results as JSON.",
    )

    args = parser.parse_args()

    try:
        catalog = load_json(args.catalog)
        schema = load_json(args.schema)
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"Error loading files: {exc}", file=sys.stderr)
        sys.exit(1)

    products = catalog.get("products", [])
    if not isinstance(products, list):
        print("Error: catalog does not contain a 'products' array.", file=sys.stderr)
        sys.exit(1)

    # Validate each product
    validation_results = []
    for product in products:
        slug = product.get("design_slug", "unknown")
        errors = validate_product(product, schema)
        validation_results.append({"design_slug": slug, "errors": errors})

    summary = generate_summary(products, validation_results)

    if args.output_json:
        output = {"validation": validation_results, "summary": summary}
        print(json.dumps(output, indent=2))
    else:
        # Validation report
        print("=" * 60)
        print("  Catalog Validation Report")
        print("=" * 60)

        has_errors = False
        for result in validation_results:
            if result["errors"]:
                has_errors = True
                print(f"\n  [FAIL] {result['design_slug']}")
                for err in result["errors"]:
                    print(f"         - {err}")
            else:
                print(f"  [ OK ] {result['design_slug']}")

        if not has_errors:
            print("\n  All products passed validation.")

        # Summary
        print()
        print("=" * 60)
        print("  Sync-Ready Summary")
        print("=" * 60)
        print(f"  Total products:  {summary['total_products']}")
        print(f"  Valid:           {summary['valid']}")
        print(f"  Invalid:         {summary['invalid']}")

        print("\n  By Status:")
        for status, count in summary["by_status"].items():
            print(f"    {status:<15} {count}")

        print("\n  By Collection:")
        for coll, count in summary["by_collection"].items():
            print(f"    {coll:<25} {count}")

        print("\n  By Provider:")
        for prov, count in summary["by_provider"].items():
            print(f"    {prov:<15} {count}")

        print("=" * 60)


if __name__ == "__main__":
    main()
