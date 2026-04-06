#!/usr/bin/env python3
"""Rename (copy) an artwork file to match the sticker-store naming convention.

Copies the source file to the destination directory with a standardized name:
    {collection}_{design}_{type}_{size}_{finish}_v{version}.{ext}

The original file is never modified or deleted.
"""

import argparse
import os
import shutil
import sys

VALID_TYPES = ("die-cut", "kiss-cut", "sheet", "bumper")
VALID_FINISHES = ("matte", "glossy", "holographic")
VALID_EXTENSIONS = {".png", ".tif", ".tiff"}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Copy and rename an artwork file to the sticker-store naming convention.",
        epilog=(
            "Example:\n"
            "  %(prog)s my_art.png \\\n"
            "    --collection ocean --design whale \\\n"
            "    --type die-cut --size 3x3 --finish matte --version 1\n"
            "\n"
            "  Output: ocean_whale_die-cut_3x3_matte_v1.png\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("source", help="Path to the source artwork file.")
    parser.add_argument(
        "--collection",
        required=True,
        help="Collection slug (lowercase, hyphens allowed). Example: ocean-life",
    )
    parser.add_argument(
        "--design",
        required=True,
        help="Design slug (lowercase, hyphens allowed). Example: happy-whale",
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=VALID_TYPES,
        dest="sticker_type",
        help="Sticker type.",
    )
    parser.add_argument(
        "--size",
        required=True,
        metavar="WxH",
        help="Size label, e.g. 3x3 or 4x6.",
    )
    parser.add_argument(
        "--finish",
        required=True,
        choices=VALID_FINISHES,
        help="Material finish.",
    )
    parser.add_argument(
        "--version",
        required=True,
        type=int,
        metavar="N",
        help="Version number (positive integer).",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        metavar="DIR",
        help="Destination directory. Defaults to the source file's directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite destination file if it already exists.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the destination path without copying.",
    )
    return parser.parse_args(argv)


def build_filename(collection, design, sticker_type, size, finish, version, ext):
    """Assemble the canonical filename."""
    return f"{collection}_{design}_{sticker_type}_{size}_{finish}_v{version}{ext}"


def main():
    args = parse_args()

    # Validate source
    if not os.path.isfile(args.source):
        print(f"ERROR: Source file not found: {args.source}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.source)[1].lower()
    if ext not in VALID_EXTENSIONS:
        print(
            f"ERROR: Unsupported file type '{ext}'. Expected: {', '.join(sorted(VALID_EXTENSIONS))}",
            file=sys.stderr,
        )
        sys.exit(1)

    # Validate version
    if args.version < 1:
        print("ERROR: Version must be a positive integer.", file=sys.stderr)
        sys.exit(1)

    # Validate size format
    import re
    if not re.match(r"^\d+x\d+$", args.size):
        print(f"ERROR: Size must be in WxH format (e.g. 3x3), got: {args.size}", file=sys.stderr)
        sys.exit(1)

    # Validate slug format
    slug_re = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    for label, value in [("collection", args.collection), ("design", args.design)]:
        if not slug_re.match(value):
            print(
                f"ERROR: --{label} must be lowercase alphanumeric with hyphens, got: '{value}'",
                file=sys.stderr,
            )
            sys.exit(1)

    # Build destination
    filename = build_filename(
        args.collection, args.design, args.sticker_type,
        args.size, args.finish, args.version, ext,
    )
    output_dir = args.output_dir or os.path.dirname(os.path.abspath(args.source))
    dest_path = os.path.join(output_dir, filename)

    if args.dry_run:
        print(dest_path)
        sys.exit(0)

    # Check destination
    if os.path.exists(dest_path) and not args.force:
        print(
            f"ERROR: Destination already exists: {dest_path}\n"
            "Use --force to overwrite.",
            file=sys.stderr,
        )
        sys.exit(1)

    # Ensure output dir exists
    os.makedirs(output_dir, exist_ok=True)

    shutil.copy2(args.source, dest_path)
    print(f"Copied: {args.source}")
    print(f"    ->  {dest_path}")


if __name__ == "__main__":
    main()
