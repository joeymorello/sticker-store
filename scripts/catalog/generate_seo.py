#!/usr/bin/env python3
"""SEO metadata generator for the sticker store catalog.

Generates optimized product titles, meta descriptions, tags, alt text,
and collection intro text using templates.
"""

import argparse
import json
import sys
from pathlib import Path
from string import Template

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_CATALOG = str(REPO_ROOT / "catalog" / "products.json")
DEFAULT_COLLECTIONS = str(REPO_ROOT / "catalog" / "collections.json")
TEMPLATE_DIR = REPO_ROOT / "templates" / "seo"

# Human-friendly labels for enum values
STICKER_TYPE_LABELS = {
    "die-cut": "Die-Cut",
    "kiss-cut": "Kiss-Cut",
    "sheet": "Sticker Sheet",
    "bumper": "Bumper Sticker",
}

MATERIAL_LABELS = {
    "matte": "Matte",
    "glossy": "Glossy",
    "holographic": "Holographic",
}

SHAPE_LABELS = {
    "circle": "Circle",
    "oval": "Oval",
    "square": "Square",
    "rectangle": "Rectangle",
    "custom-contour": "Custom Contour",
}


def load_template(name: str) -> Template:
    """Load a template file from the SEO templates directory."""
    path = TEMPLATE_DIR / name
    with open(path, "r", encoding="utf-8") as fh:
        return Template(fh.read().strip())


def build_template_vars(product: dict, collection_title: str = "") -> dict:
    """Build the variable mapping for template substitution."""
    sticker_type = product.get("sticker_type", "")
    material = product.get("material_finish", "")
    shape = product.get("shape", "")

    type_label = STICKER_TYPE_LABELS.get(sticker_type, sticker_type)
    # For "sheet" the label is already "Sticker Sheet"; others need "Sticker" appended
    type_full = type_label if sticker_type == "sheet" else f"{type_label} Sticker"

    return {
        "design_title": product.get("design_title", ""),
        "artist_name": product.get("artist_name", ""),
        "sticker_type": type_label,
        "sticker_type_full": type_full,
        "sticker_type_raw": sticker_type,
        "shape": SHAPE_LABELS.get(shape, shape),
        "shape_raw": shape,
        "size_label": product.get("size_label", ""),
        "width_inches": product.get("width_inches", ""),
        "height_inches": product.get("height_inches", ""),
        "material_finish": MATERIAL_LABELS.get(material, material),
        "material_finish_raw": material,
        "collection": collection_title or product.get("collection", ""),
        "collection_slug": product.get("collection", ""),
        "water_resistant": "Yes" if product.get("water_resistant") else "No",
        "indoor_outdoor_use": product.get("indoor_outdoor_use", ""),
        "tags": ", ".join(product.get("tags", [])),
    }


def generate_seo_for_product(
    product: dict,
    title_tpl: Template,
    meta_tpl: Template,
    alt_tpl: Template,
    collection_title: str = "",
) -> dict:
    """Generate SEO metadata for a single product."""
    variables = build_template_vars(product, collection_title)

    # Generate title; avoid redundancy when design_title already contains the type
    # e.g., "Botanical Garden Sticker Sheet" + "Sticker Sheet" -> drop the duplicate
    title = product.get("design_title", "")
    type_full = variables.get("sticker_type_full", "")
    if type_full and title.lower().endswith(type_full.lower()):
        title_vars = {**variables, "sticker_type_full": ""}
    else:
        title_vars = variables
    seo_title = title_tpl.safe_substitute(title_vars).replace("  ", " ").replace(" .", ".").replace(" |", " |").strip()

    # Generate meta description, enforce 160 char limit
    # Apply same dedup logic for meta descriptions
    if type_full and title.lower().endswith(type_full.lower()):
        meta_vars = {**variables, "sticker_type_full": ""}
    else:
        meta_vars = variables
    meta_desc = meta_tpl.safe_substitute(meta_vars).replace("  ", " ").replace(" .", ".").replace(" |", " |").strip()
    if len(meta_desc) > 160:
        meta_desc = meta_desc[:157] + "..."

    # Generate alt text for each mockup
    alt_texts = []
    mockups = product.get("mockup_assets", [])
    for mockup_path in mockups:
        filename = Path(mockup_path).stem
        # Extract placement context from filename (e.g., "cosmic-cat-nebula-laptop" -> "laptop")
        parts = filename.split("-")
        placement = parts[-1] if len(parts) > 1 else "product"
        base_alt_vars = meta_vars  # reuse dedup-aware variables
        alt_variables = {**base_alt_vars, "placement": placement, "mockup_file": filename}
        alt_text = alt_tpl.safe_substitute(alt_variables).replace("  ", " ").replace(" .", ".").strip()
        alt_texts.append(alt_text)

    # Generate enriched tags combining existing tags with SEO-relevant terms
    existing_tags = product.get("tags", [])
    seo_tags = list(existing_tags)
    type_label = STICKER_TYPE_LABELS.get(product.get("sticker_type", ""), "")
    material_label = MATERIAL_LABELS.get(product.get("material_finish", ""), "")
    for extra in [type_label.lower(), material_label.lower(), "sticker", "vinyl sticker"]:
        if extra and extra not in seo_tags:
            seo_tags.append(extra)

    return {
        "design_slug": product.get("design_slug", ""),
        "seo_title": seo_title,
        "meta_description": meta_desc,
        "tags": seo_tags,
        "alt_texts": alt_texts,
    }


def generate_collection_intro(collection: dict) -> str:
    """Generate a short intro paragraph for a collection page."""
    title = collection.get("title", "")
    description = collection.get("description", "")
    return (
        f"Explore our {title} collection. {description} "
        f"Browse unique, high-quality vinyl stickers designed by independent artists."
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate SEO metadata for sticker store products.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  %(prog)s\n"
            "  %(prog)s --slug cosmic-cat-nebula\n"
            "  %(prog)s --catalog path/to/products.json --json\n"
        ),
    )
    parser.add_argument(
        "--catalog",
        type=str,
        default=DEFAULT_CATALOG,
        help=f"Path to products.json (default: {DEFAULT_CATALOG}).",
    )
    parser.add_argument(
        "--collections",
        type=str,
        default=DEFAULT_COLLECTIONS,
        help=f"Path to collections.json (default: {DEFAULT_COLLECTIONS}).",
    )
    parser.add_argument(
        "--slug",
        type=str,
        default=None,
        help="Generate SEO for a single product by design_slug. Omit to process all.",
    )
    parser.add_argument(
        "--include-collections",
        action="store_true",
        help="Also generate intro text for each theme collection.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="output_json",
        help="Output results as JSON (default behavior, always JSON).",
    )

    args = parser.parse_args()

    try:
        catalog = json.loads(Path(args.catalog).read_text(encoding="utf-8"))
        collections_data = json.loads(Path(args.collections).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"Error loading files: {exc}", file=sys.stderr)
        sys.exit(1)

    # Build collection slug -> title lookup
    collection_lookup: dict[str, str] = {}
    for coll in collections_data.get("collections", {}).get("by_theme", []):
        collection_lookup[coll["slug"]] = coll["title"]

    # Load templates
    try:
        title_tpl = load_template("product-title-template.txt")
        meta_tpl = load_template("meta-description-template.txt")
        alt_tpl = load_template("alt-text-template.txt")
    except FileNotFoundError as exc:
        print(f"Error loading templates: {exc}", file=sys.stderr)
        sys.exit(1)

    products = catalog.get("products", [])
    if args.slug:
        products = [p for p in products if p.get("design_slug") == args.slug]
        if not products:
            print(f"Error: no product found with slug '{args.slug}'.", file=sys.stderr)
            sys.exit(1)

    # Generate SEO for products
    seo_results = []
    for product in products:
        coll_title = collection_lookup.get(product.get("collection", ""), "")
        seo = generate_seo_for_product(product, title_tpl, meta_tpl, alt_tpl, coll_title)
        seo_results.append(seo)

    output: dict = {"products": seo_results}

    # Optionally include collection intros
    if args.include_collections:
        coll_intros = []
        for coll in collections_data.get("collections", {}).get("by_theme", []):
            coll_intros.append({
                "slug": coll["slug"],
                "title": coll["title"],
                "intro_text": generate_collection_intro(coll),
            })
        output["collections"] = coll_intros

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
