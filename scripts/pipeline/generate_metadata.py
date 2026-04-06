#!/usr/bin/env python3
"""Generate a product metadata JSON entry from a validated sticker artwork file.

Parses the canonical filename to extract collection, design, sticker type, size,
and finish, then outputs a JSON object compatible with catalog/schema.json.

Outputs JSON to stdout so it can be piped or redirected.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

FILENAME_PATTERN = re.compile(
    r"^(?P<collection>[a-z0-9]+(?:-[a-z0-9]+)*)"
    r"_(?P<design>[a-z0-9]+(?:-[a-z0-9]+)*)"
    r"_(?P<type>die-cut|kiss-cut|sheet|bumper)"
    r"_(?P<size>\d+x\d+)"
    r"_(?P<finish>matte|glossy|holographic)"
    r"_v(?P<version>\d+)"
    r"\.(?:png|tiff?)$",
    re.IGNORECASE,
)

# Guess shape from dimensions: square if w==h, otherwise rectangle.
def _guess_shape(width, height):
    if width == height:
        return "square"
    return "rectangle"


def _slugify(text):
    """Convert hyphenated slug to title case."""
    return " ".join(word.capitalize() for word in text.split("-"))


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate product metadata JSON from a validated sticker artwork file.",
        epilog=(
            "Example:\n"
            "  %(prog)s ocean_whale_die-cut_3x3_matte_v1.png --artist 'Jane Doe'\n"
            "  %(prog)s ocean_whale_die-cut_3x3_matte_v1.png --provider printful --status draft\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "file",
        help="Path to the validated artwork file (must follow naming convention).",
    )
    parser.add_argument(
        "--artist",
        default="Unknown Artist",
        help="Artist or designer name (default: 'Unknown Artist').",
    )
    parser.add_argument(
        "--provider",
        choices=["printful", "printify"],
        default="printful",
        help="POD fulfillment provider (default: printful).",
    )
    parser.add_argument(
        "--status",
        choices=["draft", "qa", "published", "archived"],
        default="draft",
        help="Product lifecycle status (default: draft).",
    )
    parser.add_argument(
        "--shape",
        choices=["circle", "oval", "square", "rectangle", "custom-contour"],
        default=None,
        help="Sticker shape. If omitted, guessed from size (square if w==h, else rectangle).",
    )
    parser.add_argument(
        "--tags",
        nargs="*",
        default=None,
        metavar="TAG",
        help="Searchable tags for the product.",
    )
    parser.add_argument(
        "--retail-price",
        type=float,
        default=None,
        metavar="USD",
        help="Retail price in USD. If omitted, no price is set.",
    )
    parser.add_argument(
        "--base-cost",
        type=float,
        default=None,
        metavar="USD",
        help="Base cost from POD provider in USD.",
    )
    parser.add_argument(
        "--pretty",
        action="store_true",
        default=True,
        help="Pretty-print JSON output (default: true).",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Output compact JSON (overrides --pretty).",
    )
    return parser.parse_args(argv)


def generate_metadata(file_path, artist, provider, status, shape_override,
                       tags, retail_price, base_cost):
    """Parse filename and build a metadata dict compatible with catalog/schema.json."""
    basename = os.path.basename(file_path)
    match = FILENAME_PATTERN.match(basename)
    if not match:
        raise ValueError(
            f"Filename '{basename}' does not match the naming convention: "
            "{{collection}}_{{design}}_{{type}}_{{size}}_{{finish}}_v{{n}}.ext"
        )

    collection = match.group("collection")
    design = match.group("design")
    sticker_type = match.group("type")
    size_label = match.group("size")
    finish = match.group("finish")

    w_str, h_str = size_label.split("x")
    width = int(w_str)
    height = int(h_str)

    shape = shape_override or _guess_shape(width, height)
    design_slug = f"{collection}-{design}-{sticker_type}-{size_label}-{finish}"
    design_title = f"{_slugify(design)} {sticker_type.title()} Sticker ({size_label}\", {finish.title()})"
    now = datetime.now(timezone.utc).isoformat()

    metadata = {
        "design_slug": design_slug,
        "design_title": design_title,
        "artist_name": artist,
        "collection": collection,
        "provider": provider,
        "sticker_type": sticker_type,
        "shape": shape,
        "size_label": size_label,
        "width_inches": width,
        "height_inches": height,
        "material_finish": finish,
        "water_resistant": True,
        "indoor_outdoor_use": "both",
        "print_file_export": file_path,
        "status": status,
        "tags": tags or [collection, design, sticker_type, finish],
        "created_at": now,
        "updated_at": now,
    }

    if retail_price is not None:
        metadata["retail_price_usd"] = retail_price
    if base_cost is not None:
        metadata["base_cost_usd"] = base_cost

    return metadata


def main():
    args = parse_args()

    if not os.path.isfile(args.file):
        print(f"ERROR: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    try:
        metadata = generate_metadata(
            file_path=args.file,
            artist=args.artist,
            provider=args.provider,
            status=args.status,
            shape_override=args.shape,
            tags=args.tags,
            retail_price=args.retail_price,
            base_cost=args.base_cost,
        )
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    indent = None if args.compact else 2
    json.dump(metadata, sys.stdout, indent=indent)
    if not args.compact:
        print()  # trailing newline for readability


if __name__ == "__main__":
    main()
