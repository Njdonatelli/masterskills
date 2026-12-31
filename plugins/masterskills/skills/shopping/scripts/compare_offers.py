#!/usr/bin/env python3
"""Deterministic CLI to compare retailer and used offers by verified landed cost."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

TAX_PRESETS: dict[str, float] = {
    "oceanside": 0.0825,  # Oceanside, CA (7.75% base + 0.50% Measure X)
    "vista": 0.0825,      # Vista, CA (Costco #124)
    "san-marcos": 0.0775, # San Marcos, CA (Costco #1080 & Business Center #1581)
    "ca-base": 0.0725,    # California statewide base rate
    "exempt": 0.0,        # Groceries, tax-exempt, or cash private-party sales
}
DEFAULT_TAX_PRESET = "oceanside"
DEFAULT_TAX_RATE = TAX_PRESETS[DEFAULT_TAX_PRESET]
PRIVATE_PARTY_CHANNELS = frozenset({"used_private", "private", "cash_used"})


@dataclass(frozen=True)
class OfferResult:
    """Computed checkout and delayed-reward breakdown for a single offer."""

    retailer: str
    item: str
    price: float
    instant_savings: float
    coupons: float
    subtotal: float
    shipping: float
    fees: float
    drive_cost: float
    tax_rate: float
    tax: float
    landed_cost: float
    exec_reward: float
    card_reward: float
    rewards_value: float
    net_cost: float
    quantity: float | None
    unit: str | None
    unit_price: float | None
    net_unit_price: float | None
    in_stock: bool
    private_party: bool
    seller_tier: str | None
    price_history: str | None
    snapshot_date: str | None
    url: str | None
    notes: str | None


def _to_float(value: Any, default: float = 0.0) -> float:
    """Convert numeric input to float, falling back to default if None."""
    if value is None:
        return default
    return float(value)


def _resolve_tax_rate(
    raw: dict[str, Any],
    default_tax_rate: float,
) -> float:
    """Resolve per-offer tax rate from explicit tax_rate, tax_preset, or default."""
    if raw.get("tax_rate") is not None:
        return float(raw["tax_rate"])
    preset = raw.get("tax_preset")
    if preset is not None:
        key = str(preset).strip().lower()
        if key not in TAX_PRESETS:
            valid = ", ".join(sorted(TAX_PRESETS))
            raise ValueError(f"Unknown tax_preset '{preset}'. Valid: {valid}")
        return TAX_PRESETS[key]
    return default_tax_rate


def evaluate_offer(
    raw: dict[str, Any],
    default_tax_rate: float,
    costco_exec: bool,
    default_card_reward_pct: float,
) -> OfferResult:
    """Calculate checkout landed cost, delayed rewards, net cost, and unit price."""
    retailer = str(raw["retailer"]).strip()
    item = str(raw.get("item") or "Item").strip()
    price = _to_float(raw["price"])
    instant_savings = _to_float(raw.get("instant_savings"), 0.0)
    coupons = _to_float(raw.get("coupons"), 0.0)
    shipping = _to_float(raw.get("shipping"), 0.0)
    fees = _to_float(raw.get("fees"), 0.0)
    drive_cost = _to_float(raw.get("drive_cost"), 0.0)

    channel = str(raw.get("channel") or "").strip().lower()
    private_party = bool(raw.get("private_party", False)) or (
        channel in PRIVATE_PARTY_CHANNELS
    )

    # Private-party cash used sales carry no sales tax unless explicitly overridden.
    if raw.get("tax_exempt") is not None:
        tax_exempt = bool(raw["tax_exempt"])
    else:
        tax_exempt = private_party

    tax_rate = 0.0 if tax_exempt else _resolve_tax_rate(raw, default_tax_rate)
    subtotal = max(0.0, round(price - instant_savings - coupons, 2))
    tax = 0.0 if tax_exempt else round(subtotal * tax_rate, 2)
    charged_total = round(subtotal + shipping + fees + tax, 2)
    landed_cost = round(charged_total + drive_cost, 2)

    # Costco Executive 2% applies to pre-tax merchandise subtotal only.
    exec_applies = (not private_party) and (
        bool(raw.get("executive_2pct", False))
        or (costco_exec and "costco" in retailer.lower())
    )
    exec_reward = round(subtotal * 0.02, 2) if exec_applies else 0.0

    # Credit card rewards apply to the total charged on the card (incl. tax & shipping),
    # never to off-card cash private-party deals unless explicitly set on the offer.
    if raw.get("card_reward_pct") is not None:
        card_pct = float(raw["card_reward_pct"])
    elif private_party:
        card_pct = 0.0
    else:
        card_pct = default_card_reward_pct

    card_reward = round(charged_total * (card_pct / 100.0), 2) if card_pct > 0 else 0.0
    rewards_value = round(exec_reward + card_reward, 2)
    net_cost = round(landed_cost - rewards_value, 2)

    qty_raw = raw.get("quantity")
    quantity = float(qty_raw) if qty_raw is not None else None
    unit = str(raw["unit"]).strip() if raw.get("unit") else None

    unit_price: float | None = None
    net_unit_price: float | None = None
    if quantity is not None and quantity > 0:
        unit_price = round(landed_cost / quantity, 4)
        net_unit_price = round(net_cost / quantity, 4)

    seller_tier_raw = raw.get("seller_tier")
    seller_tier = (
        str(seller_tier_raw).strip()
        if seller_tier_raw
        else ("private" if private_party else None)
    )

    return OfferResult(
        retailer=retailer,
        item=item,
        price=round(price, 2),
        instant_savings=round(instant_savings, 2),
        coupons=round(coupons, 2),
        subtotal=subtotal,
        shipping=round(shipping, 2),
        fees=round(fees, 2),
        drive_cost=round(drive_cost, 2),
        tax_rate=tax_rate,
        tax=tax,
        landed_cost=landed_cost,
        exec_reward=exec_reward,
        card_reward=card_reward,
        rewards_value=rewards_value,
        net_cost=net_cost,
        quantity=quantity,
        unit=unit,
        unit_price=unit_price,
        net_unit_price=net_unit_price,
        in_stock=bool(raw.get("in_stock", True)),
        private_party=private_party,
        seller_tier=seller_tier,
        price_history=str(raw["price_history"]).strip() if raw.get("price_history") else None,
        snapshot_date=str(raw["snapshot_date"]).strip() if raw.get("snapshot_date") else None,
        url=str(raw["url"]).strip() if raw.get("url") else None,
        notes=str(raw["notes"]).strip() if raw.get("notes") else None,
    )


def sort_results(results: list[OfferResult], sort_by: str) -> list[OfferResult]:
    """Sort evaluated offers, placing out-of-stock items after in-stock items."""

    def key_fn(r: OfferResult) -> tuple[int, float, float]:
        stock_rank = 0 if r.in_stock else 1
        if sort_by == "net":
            return (stock_rank, r.net_cost, r.landed_cost)
        if sort_by == "unit":
            metric = r.unit_price if r.unit_price is not None else r.landed_cost
            return (stock_rank, metric, r.landed_cost)
        # Default: rank by verified checkout landed cost; break ties by net cost.
        return (stock_rank, r.landed_cost, r.net_cost)

    return sorted(results, key=key_fn)


def format_markdown(results: list[OfferResult]) -> str:
    """Format ranked offers as mobile-friendly stacked Markdown cards."""
    if not results:
        return "**No offers provided.**"

    lines: list[str] = []
    for idx, r in enumerate(results, start=1):
        status = "In Stock" if r.in_stock else "Out of Stock"
        tier = f", {r.seller_tier}" if r.seller_tier else ""
        lines.append(
            f"**{idx}. {r.retailer}: ${r.landed_cost:.2f} landed ({status}{tier})**"
        )

        savings = r.instant_savings + r.coupons
        parts = [f"${r.price:.2f}"]
        if savings > 0:
            parts.append(f"- ${savings:.2f} savings")
        if r.shipping > 0:
            parts.append(f"+ ${r.shipping:.2f} ship")
        if r.fees > 0:
            parts.append(f"+ ${r.fees:.2f} fees")
        if r.tax > 0:
            parts.append(f"+ ${r.tax:.2f} tax ({r.tax_rate * 100:.2f}%)")
        else:
            parts.append("+ $0.00 tax")
        if r.drive_cost > 0:
            parts.append(f"+ ${r.drive_cost:.2f} drive/extra")

        detail = f"{r.item}: {' '.join(parts)}"
        if r.rewards_value > 0:
            detail += (
                f" | Delayed rewards: **-${r.rewards_value:.2f}** "
                f"(net **${r.net_cost:.2f}**)"
            )
        lines.append(detail)

        if r.unit_price is not None and r.unit:
            unit_line = f"Unit: **${r.unit_price:.4f}/{r.unit}** landed"
            if r.rewards_value > 0 and r.net_unit_price is not None:
                unit_line += f" (${r.net_unit_price:.4f}/{r.unit} net)"
            lines.append(unit_line)

        meta: list[str] = []
        if r.price_history:
            meta.append(f"History: {r.price_history}")
        if r.snapshot_date:
            meta.append(f"Checked: {r.snapshot_date}")
        if r.notes:
            meta.append(r.notes)
        if meta:
            lines.append(" | ".join(meta))

        if r.url:
            lines.append(r.url)
        lines.append("")
    return "\n".join(lines).rstrip()


def _load_payload(input_path: str | None) -> tuple[list[dict[str, Any]], float | None]:
    """Load offers list and optional top-level tax_rate/tax_preset from file or stdin."""
    if input_path and input_path != "-":
        raw_text = Path(input_path).read_text(encoding="utf-8")
    else:
        raw_text = sys.stdin.read()

    data = json.loads(raw_text)
    if isinstance(data, list):
        return data, None
    if isinstance(data, dict) and isinstance(data.get("offers"), list):
        if data.get("tax_rate") is not None:
            return data["offers"], float(data["tax_rate"])
        if data.get("tax_preset") is not None:
            key = str(data["tax_preset"]).strip().lower()
            if key not in TAX_PRESETS:
                valid = ", ".join(sorted(TAX_PRESETS))
                raise ValueError(f"Unknown tax_preset '{key}'. Valid: {valid}")
            return data["offers"], TAX_PRESETS[key]
        return data["offers"], None
    raise ValueError(
        "Input JSON must be a list of offers or an object with an 'offers' list."
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Compare retailer and used offers by verified checkout landed cost."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="-",
        help="Path to JSON offers file, or '-' for stdin (default: stdin).",
    )
    parser.add_argument(
        "--tax-preset",
        choices=tuple(TAX_PRESETS.keys()),
        default=DEFAULT_TAX_PRESET,
        help=f"Local sales tax preset (default: {DEFAULT_TAX_PRESET} = 8.25%%).",
    )
    parser.add_argument(
        "--tax-rate",
        type=float,
        default=None,
        help="Explicit sales tax rate as decimal (overrides --tax-preset).",
    )
    parser.add_argument(
        "--costco-exec",
        action="store_true",
        help="Apply 2%% Costco Executive reward (pre-tax) to Costco retail offers.",
    )
    parser.add_argument(
        "--card-reward-pct",
        type=float,
        default=0.0,
        help="Default credit card reward percentage on charged total (e.g., 2.0).",
    )
    parser.add_argument(
        "--sort",
        choices=("landed", "net", "unit"),
        default="landed",
        help="Sort order (default: landed checkout cost; delayed cashback separate).",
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
        cli_tax = (
            args.tax_rate
            if args.tax_rate is not None
            else TAX_PRESETS[args.tax_preset]
        )
        effective_tax = top_tax if top_tax is not None else cli_tax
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
