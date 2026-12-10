#!/usr/bin/env python3
"""Fetch, cache, and search current Costco local warehouse and online sales ads."""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
WAREHOUSES_FILE = SKILL_ROOT / "references" / "local_costco_warehouses.json"
CACHE_DIR = SKILL_ROOT / "scripts" / ".cache"
CACHE_TTL_SECONDS = 6 * 3600
FIRECRAWL_URL = "http://localhost:3002/v1/scrape"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
BOT_GATE_MARKERS = (
    "captcha",
    "cf-chl",
    "verify you are human",
    "access denied",
    "robot check",
)

SLUG_TO_ID = {
    "san-marcos": "1080",
    "san-marcos-business": "1581",
    "vista": "124",
}


@dataclass(frozen=True)
class AdItem:
    """Single promotional item from a Costco flyer or savings page."""

    store_slug: str
    store_name: str
    name: str
    price: str | None
    valid_from: str | None
    valid_to: str | None
    source_url: str


@dataclass(frozen=True)
class StoreResult:
    """Fetch result for one store, including any browser-fallback notice."""

    store_slug: str
    store_name: str
    warehouse_id: str
    items: list[AdItem]
    notice: str | None = None
    fallback_url: str | None = None


def load_stores() -> dict[str, dict[str, Any]]:
    """Load warehouse definitions and add virtual costco-online store."""
    raw = json.loads(WAREHOUSES_FILE.read_text(encoding="utf-8"))
    by_id = {str(w["id"]): w for w in raw.get("warehouses", [])}
    stores: dict[str, dict[str, Any]] = {}
    for slug, wid in SLUG_TO_ID.items():
        if wid in by_id:
            stores[slug] = by_id[wid]
    stores["costco-online"] = {
        "id": "online",
        "name": "Costco.com Online",
        "type": "online",
        "address": "Online",
        "city": "Online",
        "state": "CA",
        "zip": "92069",
        "ad_sources": ["https://www.costco.com/warehouse-savings.html"],
    }
    return stores


def _http_get_json(url: str, timeout: int = 15) -> Any:
    """Fetch JSON from URL using stdlib urllib."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _firecrawl_scrape(url: str, timeout: int = 20) -> dict[str, Any]:
    """Scrape a URL via local Firecrawl if running."""
    payload = json.dumps({"url": url, "formats": ["markdown"]}).encode("utf-8")
    req = urllib.request.Request(
        FIRECRAWL_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _read_cache(slug: str, refresh: bool) -> list[dict[str, Any]] | None:
    """Return cached items if fresh and refresh is False."""
    if refresh:
        return None
    cache_file = CACHE_DIR / f"{slug}.json"
    if not cache_file.exists():
        return None
    if time.time() - cache_file.stat().st_mtime > CACHE_TTL_SECONDS:
        return None
    try:
        return json.loads(cache_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _write_cache(slug: str, items: list[AdItem]) -> None:
    """Persist fetched items to local cache."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{slug}.json"
    cache_file.write_text(
        json.dumps([asdict(i) for i in items], indent=2),
        encoding="utf-8",
    )


def _fetch_flipp_items(slug: str, store_name: str, flipp_url: str) -> list[AdItem]:
    """Fetch Costco flyer items from Flipp API."""
    data = _http_get_json(flipp_url)
    flyers = data.get("flyers", []) if isinstance(data, dict) else []
    costco_flyers = [
        f for f in flyers if "costco" in str(f.get("merchant", "")).lower()
    ]
    items: list[AdItem] = []
    for flyer in costco_flyers:
        fid = flyer.get("id")
        if not fid:
            continue
        detail = _http_get_json(
            f"https://backflipp.wishabi.com/flipp/flyers/{fid}?locale=en-us"
        )
        valid_from = str(flyer.get("valid_from") or "")[:10] or None
        valid_to = str(flyer.get("valid_to") or "")[:10] or None
        for entry in detail.get("items", []):
            name = str(entry.get("name") or "").strip()
            if not name:
                continue
            price_val = entry.get("current_price") or entry.get("price_text")
            items.append(
                AdItem(
                    store_slug=slug,
                    store_name=store_name,
                    name=name,
                    price=str(price_val) if price_val is not None else None,
                    valid_from=valid_from,
                    valid_to=valid_to,
                    source_url=flipp_url,
                )
            )
    return items


def fetch_store(slug: str, store: dict[str, Any], refresh: bool) -> StoreResult:
    """Fetch or load cached ad items for a store, with explicit browser fallback."""
    store_name = str(store["name"])
    wid = str(store["id"])
    sources: list[str] = list(store.get("ad_sources", []))

    cached = _read_cache(slug, refresh)
    if cached is not None:
        return StoreResult(
            store_slug=slug,
            store_name=store_name,
            warehouse_id=wid,
            items=[AdItem(**row) for row in cached],
        )

    flipp_url = next((u for u in sources if "backflipp.wishabi.com" in u), None)
    if flipp_url:
        try:
            items = _fetch_flipp_items(slug, store_name, flipp_url)
            if items:
                _write_cache(slug, items)
                return StoreResult(
                    store_slug=slug,
                    store_name=store_name,
                    warehouse_id=wid,
                    items=items,
                )
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            fallback = sources[0] if sources else flipp_url
            return StoreResult(
                store_slug=slug,
                store_name=store_name,
                warehouse_id=wid,
                items=[],
                notice=f"[UNVERIFIED / BROWSER REQUIRED] Flipp fetch failed ({exc}).",
                fallback_url=fallback,
            )

    primary_url = sources[0] if sources else "https://www.costco.com/warehouse-savings.html"
    try:
        scraped = _firecrawl_scrape(primary_url)
        md_text = str(scraped.get("data", {}).get("markdown", ""))
        lower = md_text.lower()
        if not md_text or any(m in lower for m in BOT_GATE_MARKERS):
            return StoreResult(
                store_slug=slug,
                store_name=store_name,
                warehouse_id=wid,
                items=[],
                notice="[UNVERIFIED / BROWSER REQUIRED] Source gated by CAPTCHA/auth or empty.",
                fallback_url=primary_url,
            )
        lines = [
            ln.strip("-*# ").strip()
            for ln in md_text.splitlines()
            if len(ln.strip()) > 12 and "$" in ln
        ]
        items = [
            AdItem(
                store_slug=slug,
                store_name=store_name,
                name=ln[:120],
                price=None,
                valid_from=None,
                valid_to=None,
                source_url=primary_url,
            )
            for ln in lines[:50]
        ]
        if items:
            _write_cache(slug, items)
            return StoreResult(
                store_slug=slug,
                store_name=store_name,
                warehouse_id=wid,
                items=items,
            )
        return StoreResult(
            store_slug=slug,
            store_name=store_name,
            warehouse_id=wid,
            items=[],
            notice="[UNVERIFIED / BROWSER REQUIRED] No structured deals extracted from HTML.",
            fallback_url=primary_url,
        )
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return StoreResult(
            store_slug=slug,
            store_name=store_name,
            warehouse_id=wid,
            items=[],
            notice=f"[UNVERIFIED / BROWSER REQUIRED] Firecrawl/HTTP unavailable ({exc}).",
            fallback_url=primary_url,
        )


def format_markdown(results: list[StoreResult], query: str | None) -> str:
    """Format store results as mobile-friendly stacked Markdown."""
    lines: list[str] = []
    q_lower = query.lower() if query else None
    for res in results:
        matched = [
            i for i in res.items if not q_lower or q_lower in i.name.lower()
        ]
        lines.append(f"**{res.store_name} (#{res.warehouse_id}) — {len(matched)} match(es)**")
        if res.notice:
            lines.append(f"{res.notice}")
            if res.fallback_url:
                lines.append(f"Open via chrome-devtools-mcp: {res.fallback_url}")
            lines.append("")
            continue
        for item in matched[:15]:
            price_str = f"${item.price}" if item.price else "Price in circular image"
            dates = (
                f" ({item.valid_from} to {item.valid_to})"
                if item.valid_from and item.valid_to
                else ""
            )
            lines.append(f"- **{item.name}** — {price_str}{dates}")
        if len(matched) > 15:
            lines.append(f"- ...and {len(matched) - 15} more matches.")
        lines.append("")
    return "\n".join(lines).rstrip()


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    stores = load_stores()
    parser = argparse.ArgumentParser(
        description="Fetch, cache, and search local Costco warehouse sales ads."
    )
    parser.add_argument(
        "--store",
        action="append",
        choices=(*stores.keys(), "all"),
        help="Store slug to check (repeatable; default: all).",
    )
    parser.add_argument("--query", help="Case-insensitive keyword filter.")
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Bypass local cache and fetch fresh data.",
    )
    parser.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format (default: md).",
    )
    parser.add_argument(
        "--list-stores",
        action="store_true",
        help="List configured store slugs and exit.",
    )
    args = parser.parse_args(argv)

    if args.list_stores:
        for slug, info in stores.items():
            print(f"{slug}: {info['name']} (#{info['id']})")
        return 0

    selected = list(stores.keys()) if not args.store or "all" in args.store else args.store
    results = [fetch_store(slug, stores[slug], args.refresh) for slug in selected]

    if args.format == "json":
        q_lower = args.query.lower() if args.query else None
        payload = []
        for res in results:
            d = asdict(res)
            if q_lower:
                d["items"] = [i for i in d["items"] if q_lower in i["name"].lower()]
            payload.append(d)
        print(json.dumps(payload, indent=2))
    else:
        print(format_markdown(results, args.query))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
