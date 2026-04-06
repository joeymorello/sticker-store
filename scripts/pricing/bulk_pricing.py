#!/usr/bin/env python3
"""Bulk pricing report generator.

Reads a products.json catalog file and produces a pricing report with
recommended retail prices and bundle prices for every product.
"""

import argparse
import json
import sys
from pathlib import Path

# Add parent so we can import the single-product calculator
sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculate_price import (
    BUNDLE_DISCOUNTS,
    calculate_bundle_price,
    calculate_retail_price,
)

DEFAULT_CATALOG = str(
    Path(__file__).resolve().parent.parent.parent / "catalog" / "products.json"
)


def load_products(path: str) -> list[dict]:
    """Load and return the products list from a catalog JSON file."""
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    products = data.get("products")
    if not isinstance(products, list):
        raise ValueError(f"{path} does not contain a 'products' array at the top level.")
    return products


def generate_report(
    products: list[dict],
    shipping_subsidy: float,
    target_margin: float,
) -> list[dict]:
    """Build a pricing report for every product."""
    rows = []
    for product in products:
        slug = product.get("design_slug", "unknown")
        title = product.get("design_title", slug)
        base_cost = product.get("base_cost_usd")
        if base_cost is None:
            rows.append({"design_slug": slug, "design_title": title, "error": "missing base_cost_usd"})
            continue

        try:
            pricing = calculate_retail_price(base_cost, shipping_subsidy, target_margin)
        except ValueError as exc:
            rows.append({"design_slug": slug, "design_title": title, "error": str(exc)})
            continue

        current_retail = product.get("retail_price_usd")
        row = {
            "design_slug": slug,
            "design_title": title,
            "base_cost": pricing["base_cost"],
            "recommended_retail": pricing["retail_price"],
            "current_retail": current_retail,
            "shopify_fee": pricing["shopify_fee"],
            "margin_percent": pricing["margin_percent"],
            "bundles": {},
        }

        for size in sorted(BUNDLE_DISCOUNTS.keys()):
            bundle = calculate_bundle_price(pricing["retail_price"], size)
            if bundle:
                row["bundles"][f"{size}-pack"] = {
                    "per_unit": bundle["per_unit_price"],
                    "total": bundle["bundle_total"],
                    "discount_percent": bundle["discount_percent"],
                }

        rows.append(row)
    return rows


def print_table(rows: list[dict]) -> None:
    """Pretty-print the pricing report to stdout."""
    header = (
        f"{'Product':<35} {'Base':>6} {'Rec.':>6} {'Curr.':>6} "
        f"{'Fees':>6} {'Margin':>7}  {'3-pk':>6} {'5-pk':>6} {'10-pk':>6}"
    )
    print("=" * len(header))
    print("  Bulk Pricing Report")
    print("=" * len(header))
    print(header)
    print("-" * len(header))

    for row in rows:
        if "error" in row:
            print(f"  {row['design_title']:<33} ** {row['error']}")
            continue

        bundles = row.get("bundles", {})
        b3 = bundles.get("3-pack", {}).get("per_unit", "")
        b5 = bundles.get("5-pack", {}).get("per_unit", "")
        b10 = bundles.get("10-pack", {}).get("per_unit", "")

        current = f"${row['current_retail']:.2f}" if row["current_retail"] else "  n/a"
        print(
            f"  {row['design_title']:<33} "
            f"${row['base_cost']:>5.2f} "
            f"${row['recommended_retail']:>5.2f} "
            f"{current:>6} "
            f"${row['shopify_fee']:>5.2f} "
            f"{row['margin_percent']:>5.1f}%  "
            f"${b3:>5.2f} ${b5:>5.2f} ${b10:>5.2f}"
        )

    print("=" * len(header))
    print(f"  {len(rows)} product(s) processed.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a bulk pricing report from a products.json catalog.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  %(prog)s\n"
            "  %(prog)s --catalog path/to/products.json --target-margin 0.55\n"
            "  %(prog)s --json > pricing_report.json\n"
        ),
    )
    parser.add_argument(
        "--catalog",
        type=str,
        default=DEFAULT_CATALOG,
        help=f"Path to products.json (default: {DEFAULT_CATALOG}).",
    )
    parser.add_argument(
        "--shipping-subsidy",
        type=float,
        default=0.50,
        help="Per-unit shipping subsidy (default: 0.50).",
    )
    parser.add_argument(
        "--target-margin",
        type=float,
        default=0.40,
        help="Target profit margin as a decimal (default: 0.40).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="output_json",
        help="Output results as JSON.",
    )

    args = parser.parse_args()

    try:
        products = load_products(args.catalog)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error loading catalog: {exc}", file=sys.stderr)
        sys.exit(1)

    report = generate_report(products, args.shipping_subsidy, args.target_margin)

    if args.output_json:
        print(json.dumps(report, indent=2))
    else:
        print_table(report)


if __name__ == "__main__":
    main()
