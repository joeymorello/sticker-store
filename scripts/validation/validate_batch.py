#!/usr/bin/env python3
"""Batch-validate all sticker artwork files in a directory.

Scans for PNG and TIFF files, runs validate_asset checks on each, and prints
a summary report with per-file results.

Exit code 0 = all files pass, 1 = one or more files failed, 2 = no files found.
"""

import argparse
import os
import sys

# Allow importing validate_asset from the same directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_asset import VALID_EXTENSIONS, validate


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Batch-validate sticker artwork files in a directory.",
        epilog=(
            "Example:\n"
            "  %(prog)s assets/exports/ --size 3x3\n"
            "  %(prog)s assets/exports/ --recursive\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("directory", help="Directory containing artwork files.")
    parser.add_argument(
        "--size",
        default=None,
        metavar="WxH",
        help="Expected sticker size label applied to all files (e.g. 3x3).",
    )
    parser.add_argument(
        "--min-dpi",
        type=int,
        default=300,
        metavar="N",
        help="Minimum DPI required for print (default: 300).",
    )
    parser.add_argument(
        "--skip-name-check",
        action="store_true",
        help="Skip the filename naming-convention check.",
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Recurse into subdirectories.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Only print the summary, not per-file details.",
    )
    return parser.parse_args(argv)


def collect_files(directory, recursive=False):
    """Return sorted list of PNG/TIFF files in the directory."""
    files = []
    if recursive:
        for root, _dirs, filenames in os.walk(directory):
            for fname in filenames:
                if os.path.splitext(fname)[1].lower() in VALID_EXTENSIONS:
                    files.append(os.path.join(root, fname))
    else:
        for fname in os.listdir(directory):
            full = os.path.join(directory, fname)
            if os.path.isfile(full) and os.path.splitext(fname)[1].lower() in VALID_EXTENSIONS:
                files.append(full)
    return sorted(files)


def main():
    args = parse_args()

    if not os.path.isdir(args.directory):
        print(f"ERROR: Not a directory: {args.directory}", file=sys.stderr)
        sys.exit(2)

    files = collect_files(args.directory, recursive=args.recursive)
    if not files:
        print(f"No PNG/TIFF files found in {args.directory}")
        sys.exit(2)

    passed_count = 0
    failed_count = 0
    failed_files = []

    for filepath in files:
        result = validate(
            file_path=filepath,
            size_label=args.size,
            min_dpi=args.min_dpi,
            skip_name_check=args.skip_name_check,
        )
        if result.passed:
            passed_count += 1
            if not args.quiet:
                print(f"PASS  {filepath}")
        else:
            failed_count += 1
            failed_files.append(filepath)
            if not args.quiet:
                print(f"FAIL  {filepath}")
                for c in result.checks:
                    if not c["passed"]:
                        detail = f" -- {c['detail']}" if c["detail"] else ""
                        print(f"        [{c['name']}]{detail}")

    # Summary
    total = passed_count + failed_count
    print()
    print("=" * 60)
    print(f"Batch Validation Summary")
    print(f"  Directory : {args.directory}")
    print(f"  Total     : {total}")
    print(f"  Passed    : {passed_count}")
    print(f"  Failed    : {failed_count}")
    if failed_files:
        print(f"  Failed files:")
        for f in failed_files:
            print(f"    - {f}")
    print("=" * 60)

    sys.exit(0 if failed_count == 0 else 1)


if __name__ == "__main__":
    main()
