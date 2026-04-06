#!/usr/bin/env python3
"""CLI pricing calculator for the sticker store.

Computes recommended retail prices accounting for Shopify platform fees,
target profit margins, and optional bundle discounts.
"""

import argparse
import json
import math
import sys

# Shopify payment processing fees
SHOPIFY_FEE_PERCENT = 2.9   # percent of transaction
SHOPIFY_FEE_FIXED = 0.30    # dollars per transaction

# Bundle discount tiers: bundle_size -> discount_percent
BUNDLE_DISCOUNTS = {
    3: 10,
    5: 15,
    10: 20,
}


def charm_round(price: float, direction: str = "up") -> float:
    """Round a price to the nearest .99 (charm pricing).

    direction="up"   -> next .99 at or above the price (for retail pricing)
    direction="down" -> nearest .99 at or below the price (for discounted pricing)
    """
    if direction == "down":
        whole = math.floor(price)
        candidate = whole - 0.01  # e.g. price=4.24 -> 3.99
        if candidate + 1.0 <= price:
            candidate += 1.0  # e.g. price=4.24 -> 4.99 would be too high, keep 3.99
        # Pick the .99 that is <= price
        lower = math.floor(price + 0.01) - 0.01
        return lower if lower <= price else lower - 1.0
    else:
        whole = math.ceil(price)
        return whole - 0.01 if whole - 0.01 >= price else whole + 0.99 - 0.01


def calculate_retail_price(
    base_cost: float,
    shipping_subsidy: float = 0.0,
    target_margin: float = 0.40,
) -> dict:
    """Calculate the recommended retail price.

    Formula (from pricing.json):
        retail = (base_cost + shipping_subsidy + platform_fixed)
                 / (1 - platform_percent/100 - target_margin)

    Returns a dict with the cost breakdown.
    """
    numerator = base_cost + shipping_subsidy + SHOPIFY_FEE_FIXED
    denominator = 1.0 - (SHOPIFY_FEE_PERCENT / 100.0) - target_margin

    if denominator <= 0:
        raise ValueError(
            f"Target margin {target_margin:.0%} plus platform fee "
            f"{SHOPIFY_FEE_PERCENT}% leaves no room for a viable price. "
            "Reduce the target margin."
        )

    raw_price = numerator / denominator
    retail_price = charm_round(raw_price)

    # Recalculate actual fees and margin at the rounded retail price
    shopify_fee = retail_price * (SHOPIFY_FEE_PERCENT / 100.0) + SHOPIFY_FEE_FIXED
    profit = retail_price - base_cost - shipping_subsidy - shopify_fee
    actual_margin = profit / retail_price if retail_price > 0 else 0.0

    return {
        "base_cost": round(base_cost, 2),
        "shipping_subsidy": round(shipping_subsidy, 2),
        "shopify_fee": round(shopify_fee, 2),
        "margin_dollar": round(profit, 2),
        "margin_percent": round(actual_margin * 100, 1),
        "retail_price": round(retail_price, 2),
    }


def calculate_bundle_price(retail_price: float, bundle_size: int) -> dict | None:
    """Apply a bundle discount to the per-unit retail price."""
    discount_pct = BUNDLE_DISCOUNTS.get(bundle_size)
    if discount_pct is None:
        return None
    discounted = retail_price * (1 - discount_pct / 100.0)
    per_unit = charm_round(discounted, direction="down")
    return {
        "bundle_size": bundle_size,
        "discount_percent": discount_pct,
        "per_unit_price": round(per_unit, 2),
        "bundle_total": round(per_unit * bundle_size, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate recommended retail price for a sticker product.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  %(prog)s 1.95\n"
            "  %(prog)s 2.10 --shipping-subsidy 0.50 --target-margin 0.55\n"
            "  %(prog)s 1.95 --bundle-size 5\n"
        ),
    )
    parser.add_argument(
        "base_cost",
        type=float,
        help="Base production cost from the POD provider (USD).",
    )
    parser.add_argument(
        "--shipping-subsidy",
        type=float,
        default=0.0,
        help="Per-unit shipping subsidy amount (default: 0.00).",
    )
    parser.add_argument(
        "--target-margin",
        type=float,
        default=0.40,
        help="Target profit margin as a decimal, e.g. 0.40 for 40%% (default: 0.40).",
    )
    parser.add_argument(
        "--bundle-size",
        type=int,
        choices=sorted(BUNDLE_DISCOUNTS.keys()),
        default=None,
        help="Bundle size to calculate a discounted bundle price.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="output_json",
        help="Output results as JSON.",
    )

    args = parser.parse_args()

    try:
        result = calculate_retail_price(
            base_cost=args.base_cost,
            shipping_subsidy=args.shipping_subsidy,
            target_margin=args.target_margin,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    bundle = None
    if args.bundle_size is not None:
        bundle = calculate_bundle_price(result["retail_price"], args.bundle_size)
        if bundle:
            result["bundle"] = bundle

    if args.output_json:
        print(json.dumps(result, indent=2))
    else:
        print("=" * 42)
        print("  Sticker Pricing Breakdown")
        print("=" * 42)
        print(f"  Base cost:          ${result['base_cost']:.2f}")
        print(f"  Shipping subsidy:   ${result['shipping_subsidy']:.2f}")
        print(f"  Shopify fees:       ${result['shopify_fee']:.2f}")
        print(f"  Margin:             ${result['margin_dollar']:.2f} ({result['margin_percent']}%)")
        print("-" * 42)
        print(f"  Retail price:       ${result['retail_price']:.2f}")
        if bundle:
            print()
            print(f"  Bundle ({bundle['bundle_size']}-pack, {bundle['discount_percent']}% off):")
            print(f"    Per unit:         ${bundle['per_unit_price']:.2f}")
            print(f"    Bundle total:     ${bundle['bundle_total']:.2f}")
        print("=" * 42)


if __name__ == "__main__":
    main()
