"""Search vetted handmade and artisan marketplaces similar to Etsy.

Uses Python stdlib only so it runs cleanly without extra pip installs.
Live-fetches Artisans Cooperative, NOVICA, Ten Thousand Villages,
Fair Trade Winds, and GOODEE; prints pre-filtered browser URLs for
JS/Akamai-gated sites (Uncommon Goods, Michaels MakerPlace, Folksy,
and optional Etsy baseline).
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import html
import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "references" / "handmade_marketplaces.json"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


@dataclass(frozen=True)
class HandmadeListing:
    """Normalized handmade product listing across artisan marketplaces."""

    source: str
    title: str
    price: float | None
    price_text: str
    url: str
    maker: str | None = None
    in_stock: bool | None = None


@dataclass(frozen=True)
class SourceResult:
    """Search result container for a single handmade marketplace."""

    source: str
    listings: list[HandmadeListing]
    notice: str | None = None
    search_url: str | None = None


def load_config() -> dict:
    """Load verified handmade marketplace registry."""
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def fetch_text(url: str, timeout: int = 15) -> str:
    """Fetch a public HTML or JSON endpoint with a desktop User-Agent."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def parse_price(raw: str | float | int | None) -> float | None:
    """Extract a numeric USD price from strings like '$34.95' or numeric values."""
    if raw is None:
        return None
    if isinstance(raw, (int, float)):
        return float(raw)
    cleaned = re.sub(r"[^0-9.]", "", str(raw))
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def filter_by_price(
    listings: list[HandmadeListing],
    min_price: float | None,
    max_price: float | None,
) -> list[HandmadeListing]:
    """Filter listings by optional min/max price bounds."""
    out: list[HandmadeListing] = []
    for item in listings:
        if item.price is None:
            if min_price is None and max_price is None:
                out.append(item)
            continue
        if min_price is not None and item.price < min_price:
            continue
        if max_price is not None and item.price > max_price:
            continue
        out.append(item)
    return out


def search_artisans_coop(
    query: str,
    min_price: float | None,
    max_price: float | None,
    limit: int,
) -> SourceResult:
    """Search Artisans Cooperative (US worker-owned handmade marketplace)."""
    search_url = "https://shop.artisans.coop/?" + urllib.parse.urlencode(
        {
            "match": "all",
            "subcats": "Y",
            "pcode_from_q": "Y",
            "pshort": "Y",
            "pfull": "Y",
            "pname": "Y",
            "pkeywords": "Y",
            "search_performed": "Y",
            "q": query,
            "dispatch": "products.search",
        }
    )
    try:
        body = fetch_text(search_url)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return SourceResult(
            source="Artisans Cooperative",
            listings=[],
            notice=f"Fetch failed ({exc}); open URL in browser.",
            search_url=search_url,
        )

    listings: list[HandmadeListing] = []
    seen: set[str] = set()
    for card in body.split('class="ty-grid-list__item ')[1:]:
        link_match = re.search(
            r'href="(https://shop\.artisans\.coop/[^"]+)"[^>]*class="product-title"[^>]*>([^<]+)<',
            card,
        )
        if not link_match:
            link_match = re.search(
                r'class="product-title"[^>]*href="(https://shop\.artisans\.coop/[^"]+)"[^>]*>([^<]+)<',
                card,
            )
        if not link_match:
            continue

        item_url = html.unescape(link_match.group(1)).strip()
        if item_url in seen:
            continue
        seen.add(item_url)
        title = html.unescape(link_match.group(2)).strip()

        price_nums = [
            p.strip()
            for p in re.findall(r'ty-price-num[^>]*>([^<]+)<', card)
            if re.search(r"\d", p)
        ]
        price_val = parse_price(price_nums[0]) if price_nums else None
        price_text = f"${price_val:.2f}" if price_val is not None else "Price on page"

        listings.append(
            HandmadeListing(
                source="Artisans Cooperative",
                title=title,
                price=price_val,
                price_text=price_text,
                url=item_url,
                maker="US Cooperative Maker",
                in_stock=True,
            )
        )

    filtered = filter_by_price(listings, min_price, max_price)[:limit]
    notice = None
    if not filtered:
        notice = "0 matches for exact all-word query; try a shorter 1-word keyword."
    return SourceResult(
        source="Artisans Cooperative",
        listings=filtered,
        notice=notice,
        search_url=search_url,
    )


def search_novica(
    query: str,
    min_price: float | None,
    max_price: float | None,
    limit: int,
) -> SourceResult:
    """Search NOVICA (fair-trade global handmade artisans) via JSON-LD ItemList."""
    encoded_q = urllib.parse.quote(query.strip())
    search_url = f"https://www.novica.com/{encoded_q}/s/"
    try:
        body = fetch_text(search_url)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return SourceResult(
            source="NOVICA",
            listings=[],
            notice=f"Fetch failed ({exc}); open URL in browser.",
            search_url=search_url,
        )

    # Extract artisan attribution per product ID from HTML attributes
    maker_map: dict[str, str] = {}
    for m in re.finditer(
        r'data-linkproductid="(\d+)"[^>]*data-artistname="([^"]+)"[^>]*data-regionname="([^"]+)"',
        body,
    ):
        maker_map[m.group(1)] = f"{html.unescape(m.group(2))} ({html.unescape(m.group(3))})"

    listings: list[HandmadeListing] = []
    seen: set[str] = set()
    for raw_ld in re.findall(
        r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I
    ):
        try:
            payload = json.loads(raw_ld, strict=False)
        except json.JSONDecodeError:
            continue

        nodes = payload if isinstance(payload, list) else [payload]
        for node in nodes:
            if not isinstance(node, dict):
                continue
            elements = node.get("itemListElement") if node.get("@type") == "ItemList" else None
            if not isinstance(elements, list):
                continue
            for entry in elements:
                item = entry.get("item", {}) if isinstance(entry, dict) else {}
                if not isinstance(item, dict) or item.get("@type") != "Product":
                    continue
                offers = item.get("offers", {})
                if isinstance(offers, list):
                    offers = offers[0] if offers else {}
                item_url = str(offers.get("url") or item.get("url") or "").strip()
                if not item_url or item_url in seen:
                    continue
                seen.add(item_url)

                title = html.unescape(str(item.get("name") or "")).strip()
                price_val = parse_price(offers.get("price"))
                price_text = f"${price_val:.2f}" if price_val is not None else "Price on page"
                sku = str(item.get("sku") or item.get("productID") or "")
                avail_str = str(offers.get("availability") or "")
                in_stock = "InStock" in avail_str if avail_str else None

                listings.append(
                    HandmadeListing(
                        source="NOVICA",
                        title=title,
                        price=price_val,
                        price_text=price_text,
                        url=item_url,
                        maker=maker_map.get(sku),
                        in_stock=in_stock,
                    )
                )

    filtered = filter_by_price(listings, min_price, max_price)[:limit]
    return SourceResult(
        source="NOVICA",
        listings=filtered,
        notice=None if filtered else "0 matches within filters.",
        search_url=search_url,
    )


def search_shopify_artisan(
    source_name: str,
    base_url: str,
    query: str,
    min_price: float | None,
    max_price: float | None,
    limit: int,
) -> SourceResult:
    """Search Shopify-backed fair-trade/curated handmade shops via suggest.json."""
    host = base_url.rstrip("/")
    fetch_limit = max(limit * 2, 10)
    api_url = (
        f"{host}/search/suggest.json?"
        + urllib.parse.urlencode(
            {
                "q": query,
                "resources[type]": "product",
                "resources[limit]": min(fetch_limit, 10),
            }
        )
    )
    web_url = f"{host}/search?q={urllib.parse.quote_plus(query)}"
    try:
        raw = fetch_text(api_url)
        data = json.loads(raw)
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        return SourceResult(
            source=source_name,
            listings=[],
            notice=f"Fetch failed ({exc}); open URL in browser.",
            search_url=web_url,
        )

    products = (
        data.get("resources", {}).get("results", {}).get("products", [])
    )
    listings: list[HandmadeListing] = []
    seen: set[str] = set()
    for prod in products:
        if not isinstance(prod, dict):
            continue
        rel_url = str(prod.get("url") or "").split("?")[0]
        if not rel_url:
            continue
        full_url = rel_url if rel_url.startswith("http") else f"{host}{rel_url}"
        if full_url in seen:
            continue
        seen.add(full_url)

        title = html.unescape(str(prod.get("title") or "")).strip()
        price_val = parse_price(prod.get("price"))
        price_text = f"${price_val:.2f}" if price_val is not None else "Price on page"
        vendor = prod.get("vendor")
        available = prod.get("available")

        listings.append(
            HandmadeListing(
                source=source_name,
                title=title,
                price=price_val,
                price_text=price_text,
                url=full_url,
                maker=str(vendor).strip() if vendor else None,
                in_stock=bool(available) if available is not None else None,
            )
        )

    filtered = filter_by_price(listings, min_price, max_price)[:limit]
    return SourceResult(
        source=source_name,
        listings=filtered,
        notice=None if filtered else "0 matches within filters.",
        search_url=web_url,
    )


def build_browser_result(
    name: str,
    template: str,
    why_browser: str,
    query: str,
) -> SourceResult:
    """Return a pre-filtered browser URL for JS/Akamai-gated marketplaces."""
    url = template.format(query=urllib.parse.quote_plus(query))
    return SourceResult(
        source=name,
        listings=[],
        notice=f"[BROWSER REQUIRED] {why_browser}",
        search_url=url,
    )


def format_markdown(results: list[SourceResult], query: str) -> str:
    """Render concise mobile-friendly Markdown output."""
    lines: list[str] = [f"### Handmade Search: `{query}`", ""]
    for res in results:
        lines.append(f"**{res.source}** ({len(res.listings)} match(es))")
        if res.notice:
            lines.append(f"- {res.notice}")
        if res.search_url and not res.listings:
            lines.append(f"- Search URL: {res.search_url}")
        for item in res.listings:
            maker_part = f" — *{item.maker}*" if item.maker else ""
            stock_part = " [Out of stock]" if item.in_stock is False else ""
            lines.append(
                f"- **{item.price_text}** — {item.title}{maker_part}{stock_part} | {item.url}"
            )
        lines.append("")
    return "\n".join(lines).strip()


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Search vetted handmade/artisan marketplaces similar to Etsy."
    )
    parser.add_argument("--query", required=True, help="Search keyword(s)")
    parser.add_argument("--min-price", type=float, default=None, help="Minimum USD price")
    parser.add_argument("--max-price", type=float, default=None, help="Maximum USD price")
    parser.add_argument(
        "--source",
        default="all",
        choices=[
            "all",
            "artisans-coop",
            "novica",
            "ten-thousand-villages",
            "fair-trade-winds",
            "goodee",
            "browser",
        ],
        help="Marketplace subset to query (default: all)",
    )
    parser.add_argument(
        "--include-etsy",
        action="store_true",
        help="Also emit a pre-filtered Etsy US-shipping URL for baseline comparison",
    )
    parser.add_argument("--limit", type=int, default=5, help="Max results per source (default: 5)")
    parser.add_argument(
        "--format",
        default="md",
        choices=["md", "json"],
        help="Output format (default: md)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv if argv is not None else sys.argv[1:])
    cfg = load_config()
    results: list[SourceResult] = []

    if args.source in ("all", "artisans-coop"):
        results.append(
            search_artisans_coop(args.query, args.min_price, args.max_price, args.limit)
        )
    if args.source in ("all", "novica"):
        results.append(
            search_novica(args.query, args.min_price, args.max_price, args.limit)
        )
    if args.source in ("all", "ten-thousand-villages"):
        results.append(
            search_shopify_artisan(
                "Ten Thousand Villages",
                "https://www.tenthousandvillages.com",
                args.query,
                args.min_price,
                args.max_price,
                args.limit,
            )
        )
    if args.source in ("all", "fair-trade-winds"):
        results.append(
            search_shopify_artisan(
                "Fair Trade Winds",
                "https://www.fairtradewinds.net",
                args.query,
                args.min_price,
                args.max_price,
                args.limit,
            )
        )
    if args.source in ("all", "goodee"):
        results.append(
            search_shopify_artisan(
                "GOODEE",
                "https://www.goodeeworld.com",
                args.query,
                args.min_price,
                args.max_price,
                args.limit,
            )
        )

    if args.source in ("all", "browser"):
        browser_cfg = cfg.get("browser_routed_sources", {})
        for key in ("uncommon-goods", "makerplace", "folksy"):
            entry = browser_cfg.get(key)
            if entry:
                results.append(
                    build_browser_result(
                        entry["name"],
                        entry["search_template"],
                        entry["why_browser"],
                        args.query,
                    )
                )
        if args.include_etsy and "etsy" in browser_cfg:
            entry = browser_cfg["etsy"]
            results.append(
                build_browser_result(
                    entry["name"],
                    entry["search_template"],
                    entry["why_browser"],
                    args.query,
                )
            )

    if args.format == "json":
        payload = [
            {
                "source": r.source,
                "notice": r.notice,
                "search_url": r.search_url,
                "listings": [asdict(item) for item in r.listings],
            }
            for r in results
        ]
        print(json.dumps(payload, indent=2))
    else:
        print(format_markdown(results, args.query))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
