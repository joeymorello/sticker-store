#!/usr/bin/env python3
"""Validate a sticker artwork file for print-readiness and naming conventions.

Checks file format, DPI, dimensions, color mode, transparency, and filename
against the sticker-store naming convention.

Exit code 0 = all checks pass, 1 = one or more checks failed.
"""

import argparse
import os
import re
import sys

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(2)

# Naming convention: {collection}_{design}_{type}_{size}_{finish}_v{n}.{ext}
FILENAME_PATTERN = re.compile(
    r"^[a-z0-9]+(?:-[a-z0-9]+)*"   # collection
    r"_[a-z0-9]+(?:-[a-z0-9]+)*"   # design
    r"_(?:die-cut|kiss-cut|sheet|bumper)"  # type
    r"_\d+x\d+"                     # size (e.g. 3x3)
    r"_(?:matte|glossy|holographic)"  # finish
    r"_v\d+"                        # version
    r"\.(?:png|tiff?)$",            # extension
    re.IGNORECASE,
)

VALID_EXTENSIONS = {".png", ".tif", ".tiff"}

# Minimum pixel dimensions per size label (width_inches x height_inches at 300 DPI).
# Common sticker sizes shipped by Printful.
MINIMUM_DIMENSIONS = {
    "2x2": (600, 600),
    "3x3": (900, 900),
    "4x4": (1200, 1200),
    "4x6": (1200, 1800),
    "5x5": (1500, 1500),
    "5x7": (1500, 2100),
    "6x6": (1800, 1800),
}

MIN_DPI = 300


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate a sticker artwork file for print-readiness.",
        epilog=(
            "Example:\n"
            "  %(prog)s assets/exports/ocean_whale_die-cut_3x3_matte_v1.png --size 3x3\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("file", help="Path to the artwork file (PNG or TIFF).")
    parser.add_argument(
        "--size",
        default=None,
        metavar="WxH",
        help=(
            "Expected sticker size label (e.g. 3x3, 4x6). "
            "Used to check minimum pixel dimensions at 300 DPI. "
            f"Known sizes: {', '.join(sorted(MINIMUM_DIMENSIONS))}. "
            "Custom WxH values are also accepted."
        ),
    )
    parser.add_argument(
        "--min-dpi",
        type=int,
        default=MIN_DPI,
        metavar="N",
        help=f"Minimum DPI required for print (default: {MIN_DPI}).",
    )
    parser.add_argument(
        "--skip-name-check",
        action="store_true",
        help="Skip the filename naming-convention check.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress detailed output; only print PASS/FAIL summary line.",
    )
    return parser.parse_args(argv)


def _parse_size(size_label):
    """Parse a WxH size label into minimum pixel dimensions at 300 DPI."""
    if size_label in MINIMUM_DIMENSIONS:
        return MINIMUM_DIMENSIONS[size_label]
    m = re.match(r"^(\d+)x(\d+)$", size_label)
    if m:
        w, h = int(m.group(1)), int(m.group(2))
        return (w * 300, h * 300)
    return None


class ValidationResult:
    """Collects pass/fail results for individual checks."""

    def __init__(self):
        self.checks = []

    def add(self, name, passed, detail=""):
        self.checks.append({"name": name, "passed": passed, "detail": detail})

    @property
    def passed(self):
        return all(c["passed"] for c in self.checks)

    def report(self, quiet=False):
        lines = []
        for c in self.checks:
            status = "PASS" if c["passed"] else "FAIL"
            line = f"  [{status}] {c['name']}"
            if c["detail"]:
                line += f" -- {c['detail']}"
            lines.append(line)

        summary = "PASS" if self.passed else "FAIL"
        if quiet:
            return summary
        return f"Result: {summary}\n" + "\n".join(lines)


def validate(file_path, size_label=None, min_dpi=MIN_DPI, skip_name_check=False):
    """Run all validation checks on the given file. Returns a ValidationResult."""
    result = ValidationResult()

    # 1. File existence
    if not os.path.isfile(file_path):
        result.add("file_exists", False, f"File not found: {file_path}")
        return result
    result.add("file_exists", True)

    # 2. Extension
    ext = os.path.splitext(file_path)[1].lower()
    if ext in VALID_EXTENSIONS:
        result.add("file_format", True, f"Extension: {ext}")
    else:
        result.add("file_format", False, f"Expected PNG or TIFF, got: {ext}")
        return result  # cannot open with Pillow reliably

    # 3. Filename convention
    if not skip_name_check:
        basename = os.path.basename(file_path)
        if FILENAME_PATTERN.match(basename):
            result.add("naming_convention", True, basename)
        else:
            result.add(
                "naming_convention",
                False,
                f"'{basename}' does not match "
                "{{collection}}_{{design}}_{{type}}_{{size}}_{{finish}}_v{{n}}.ext",
            )

    # 4. Open image and inspect
    try:
        img = Image.open(file_path)
    except Exception as exc:
        result.add("image_readable", False, str(exc))
        return result
    result.add("image_readable", True)

    # 5. Color mode
    mode = img.mode
    if mode in ("RGBA", "CMYK"):
        result.add("color_mode", True, f"Mode: {mode}")
    else:
        result.add("color_mode", False, f"Expected RGBA or CMYK, got: {mode}")

    # 6. Alpha channel / transparency
    has_alpha = mode in ("RGBA", "LA", "PA") or "transparency" in img.info
    if has_alpha:
        result.add("alpha_channel", True, "Image has alpha/transparency")
    else:
        result.add("alpha_channel", False, "No alpha channel detected")

    # 7. DPI
    dpi_info = img.info.get("dpi")
    if dpi_info:
        x_dpi, y_dpi = dpi_info
        effective_dpi = min(float(x_dpi), float(y_dpi))
        if effective_dpi >= min_dpi - 0.5:  # tolerance for floating-point DPI metadata
            result.add("min_dpi", True, f"DPI: {x_dpi}x{y_dpi}")
        else:
            result.add("min_dpi", False, f"DPI {x_dpi}x{y_dpi} below minimum {min_dpi}")
    else:
        result.add("min_dpi", False, f"No DPI metadata found (need >= {min_dpi})")

    # 8. Minimum dimensions
    if size_label:
        min_dims = _parse_size(size_label)
        if min_dims is None:
            result.add("min_dimensions", False, f"Cannot parse size label: {size_label}")
        else:
            w, h = img.size
            min_w, min_h = min_dims
            if w >= min_w and h >= min_h:
                result.add(
                    "min_dimensions",
                    True,
                    f"{w}x{h}px >= {min_w}x{min_h}px for size {size_label}",
                )
            else:
                result.add(
                    "min_dimensions",
                    False,
                    f"{w}x{h}px below {min_w}x{min_h}px required for size {size_label}",
                )

    return result


def main():
    args = parse_args()
    result = validate(
        file_path=args.file,
        size_label=args.size,
        min_dpi=args.min_dpi,
        skip_name_check=args.skip_name_check,
    )
    print(result.report(quiet=args.quiet))
    sys.exit(0 if result.passed else 1)


if __name__ == "__main__":
    main()
