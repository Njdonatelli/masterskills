#!/usr/bin/env python3
"""Deterministic CLI to compare retailer offers by landed and net unit cost."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

DEFAULT_TAX_RATE = 0.0825  # Oceanside, CA baseline sales tax


@dataclass(frozen=True)
class OfferResult:
    """Computed cost breakdown for a single retailer offer."""

    retailer: str
    item: str
    price: float
    instant_savings: float
    coupons: float
    subtotal: float
    shipping: float
    tax_rate: float
    tax: float
    landed_cost: float
    rewards_value: float
    net_cost: float
    quantity: float | None
    unit: str | None
    unit_price: float | None
    net_unit_price: float | None
    in_stock: bool
    url: str | None
    notes: str | None


def _to_float(value: Any, default: float = 0.0) -> float:
    """Convert numeric input to float, falling back to default if None."""
    if value is None:
        return default
    return float(value)


def evaluate_offer(
    raw: dict[str, Any],
    default_tax_rate: float,
    costco_exec: bool,
    default_card_reward_pct: float,
) -> OfferResult:
    """Calculate landed cost, rewards, net cost, and unit price for one offer."""
    retailer = str(raw["retailer"]).strip()
    item = str(raw.get("item") or "Item").strip()
    price = _to_float(raw["price"])
    instant_savings = _to_float(raw.get("instant_savings"), 0.0)
    coupons = _to_float(raw.get("coupons"), 0.0)
    shipping = _to_float(raw.get("shipping"), 0.0)
    tax_exempt = bool(raw.get("tax_exempt", False))
    tax_rate = _to_float(raw.get("tax_rate"), default_tax_rate)

    subtotal = max(0.0, round(price - instant_savings - coupons, 2))
    tax = 0.0 if tax_exempt else round(subtotal * tax_rate, 2)
    landed_cost = round(subtotal + shipping + tax, 2)

    exec_applies = bool(raw.get("executive_2pct", False)) or (
        costco_exec and "costco" in retailer.lower()
    )
    card_pct = _to_float(raw.get("card_reward_pct"), default_card_reward_pct)
    reward_rate = (0.02 if exec_applies else 0.0) + (card_pct / 100.0)
    rewards_value = round(subtotal * reward_rate, 2)
    net_cost = round(landed_cost - rewards_value, 2)

    qty_raw = raw.get("quantity")
    quantity = float(qty_raw) if qty_raw is not None else None
    unit = str(raw["unit"]).strip() if raw.get("unit") else None

    unit_price: float | None = None
    net_unit_price: float | None = None
    if quantity is not None and quantity > 0:
        unit_price = round(landed_cost / quantity, 4)
        net_unit_price = round(net_cost / quantity, 4)

    return OfferResult(
        retailer=retailer,
        item=item,
        price=round(price, 2),
        instant_savings=round(instant_savings, 2),
        coupons=round(coupons, 2),
        subtotal=subtotal,
        shipping=round(shipping, 2),
        tax_rate=tax_rate,
        tax=tax,
        landed_cost=landed_cost,
        rewards_value=rewards_value,
        net_cost=net_cost,
        quantity=quantity,
        unit=unit,
        unit_price=unit_price,
        net_unit_price=net_unit_price,
        in_stock=bool(raw.get("in_stock", True)),
        url=str(raw["url"]).strip() if raw.get("url") else None,
        notes=str(raw["notes"]).strip() if raw.get("notes") else None,
    )


def sort_results(results: list[OfferResult], sort_by: str) -> list[OfferResult]:
    """Sort evaluated offers, placing out-of-stock items after in-stock items."""

    def key_fn(r: OfferResult) -> tuple[int, float]:
        stock_rank = 0 if r.in_stock else 1
        if sort_by == "landed":
            return (stock_rank, r.landed_cost)
        if sort_by == "unit":
            metric = r.net_unit_price if r.net_unit_price is not None else r.net_cost
            return (stock_rank, metric)
        return (stock_rank, r.net_cost)

    return sorted(results, key=key_fn)


def format_markdown(results: list[OfferResult]) -> str:
    """Format ranked offers as mobile-friendly stacked Markdown cards."""
    if not results:
        return "**No offers provided.**"

    lines: list[str] = []
    for idx, r in enumerate(results, start=1):
        status = "In Stock" if r.in_stock else "Out of Stock"
        lines.append(f"**{idx}. {r.retailer} — ${r.net_cost:.2f} net ({status})**")
        savings = r.instant_savings + r.coupons
        detail = (
            f"{r.item}: **${r.landed_cost:.2f} landed** "
            f"(${r.price:.2f} - ${savings:.2f} savings + ${r.shipping:.2f} ship + ${r.tax:.2f} tax)"
        )
        if r.rewards_value > 0:
            detail += f" | **-${r.rewards_value:.2f} rewards**"
        lines.append(detail)
        if r.unit_price is not None and r.unit:
            lines.append(
                f"Unit: **${r.net_unit_price:.4f}/{r.unit}** "
                f"(${r.unit_price:.4f}/{r.unit} before rewards)"
            )
        if r.notes:
            lines.append(f"Note: {r.notes}")
        if r.url:
            lines.append(r.url)
        lines.append("")
    return "\n".join(lines).rstrip()


def _load_payload(input_path: str | None) -> tuple[list[dict[str, Any]], float | None]:
    """Load offers list and optional top-level tax_rate from file or stdin."""
    if input_path and input_path != "-":
        raw_text = Path(input_path).read_text(encoding="utf-8")
    else:
        raw_text = sys.stdin.read()

    data = json.loads(raw_text)
    if isinstance(data, list):
        return data, None
    if isinstance(data, dict) and isinstance(data.get("offers"), list):
        top_tax = data.get("tax_rate")
        return data["offers"], float(top_tax) if top_tax is not None else None
    raise ValueError("Input JSON must be a list of offers or an object with an 'offers' list.")


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Compare retailer offers by landed cost, rewards, and unit price."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="-",
        help="Path to JSON offers file, or '-' for stdin (default: stdin).",
    )
    parser.add_argument(
        "--tax-rate",
        type=float,
        default=DEFAULT_TAX_RATE,
        help=f"Default sales tax rate as decimal (default: {DEFAULT_TAX_RATE}).",
    )
    parser.add_argument(
        "--costco-exec",
        action="store_true",
        help="Apply 2%% Costco Executive reward to offers whose retailer includes 'Costco'.",
    )
    parser.add_argument(
        "--card-reward-pct",
        type=float,
        default=0.0,
        help="Default credit card reward percentage (e.g., 2.0 for 2%%).",
    )
    parser.add_argument(
        "--sort",
        choices=("net", "landed", "unit"),
        default="net",
        help="Sort order (default: net).",
    )
    parser.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format (default: md).",
    )
    args = parser.parse_args(argv)

    try:
        offers, top_tax = _load_payload(args.input)
        effective_tax = top_tax if top_tax is not None else args.tax_rate
        results = [
            evaluate_offer(o, effective_tax, args.costco_exec, args.card_reward_pct)
            for o in offers
        ]
        ranked = sort_results(results, args.sort)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps([asdict(r) for r in ranked], indent=2))
    else:
        print(format_markdown(ranked))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
