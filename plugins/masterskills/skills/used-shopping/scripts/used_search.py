"""Search local used-item marketplaces (Craigslist North SD, OfferUp, FB URL).

Uses Python stdlib only so it runs cleanly without extra pip installs.
Facebook Marketplace is never scraped anonymously; the script outputs a
pre-filtered URL for signed-in chrome-devtools-mcp inspection.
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
CONFIG_PATH = BASE_DIR / "references" / "local_marketplaces.json"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


@dataclass(frozen=True)
class UsedListing:
    """Normalized used-item listing across local marketplaces."""

    source: str
    title: str
    price: float | None
    price_text: str
    location: str
    url: str
    condition: str | None = None


@dataclass(frozen=True)
class SourceResult:
    """Search result container for a single marketplace."""

    source: str
    listings: list[UsedListing]
    notice: str | None = None
    search_url: str | None = None


def load_config() -> dict:
    """Load local marketplace configuration."""
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def fetch_html(url: str, timeout: int = 15) -> str:
    """Fetch a public HTML page with a standard desktop User-Agent."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def parse_price(raw: str | None) -> float | None:
    """Extract numeric dollar amount from strings like '$1,250' or '40'."""
    if not raw:
        return None
    cleaned = re.sub(r"[^0-9.]", "", raw)
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def filter_by_price(
    listings: list[UsedListing],
    min_price: float | None,
    max_price: float | None,
) -> list[UsedListing]:
    """Filter listings by optional min/max price bounds."""
    out: list[UsedListing] = []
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


def search_craigslist(
    query: str,
    postal: str,
    radius: int,
    min_price: float | None,
    max_price: float | None,
    limit: int,
) -> SourceResult:
    """Search Craigslist North San Diego County (nsd) via static HTML."""
    params: dict[str, str | int] = {
        "query": query,
        "postal": postal,
        "search_distance": radius,
    }
    if min_price is not None:
        params["min_price"] = int(min_price)
    if max_price is not None:
        params["max_price"] = int(max_price)

    url = (
        "https://sandiego.craigslist.org/search/nsd/sss?"
        + urllib.parse.urlencode(params)
    )
    try:
        body = fetch_html(url)
    except (urllib.error.URLError, TimeoutError) as exc:
        return SourceResult(
            source="Craigslist North SD",
            listings=[],
            notice=f"[UNVERIFIED] HTTP error fetching Craigslist ({exc}).",
            search_url=url,
        )

    pattern = re.compile(
        r'<li class="cl-static-search-result"[^>]*title="([^"]+)"[^>]*>.*?'
        r'<a href="([^"]+)".*?'
        r'<div class="price">([^<]*)</div>.*?'
        r'<div class="location">([^<]*)</div>',
        re.S,
    )
    seen: set[str] = set()
    listings: list[UsedListing] = []
    for raw_title, link, raw_price, raw_loc in pattern.findall(body):
        if link in seen:
            continue
        seen.add(link)
        price_str = html.unescape(raw_price).strip() or "Unlisted"
        listings.append(
            UsedListing(
                source="Craigslist",
                title=html.unescape(raw_title).strip(),
                price=parse_price(price_str),
                price_text=price_str,
                location=" ".join(html.unescape(raw_loc).split()) or "North SD",
                url=link,
            )
        )

    filtered = filter_by_price(listings, min_price, max_price)
    filtered.sort(key=lambda x: (x.price is None, x.price or 0.0))
    return SourceResult(
        source="Craigslist North SD",
        listings=filtered[:limit],
        search_url=url,
    )


def search_offerup(
    query: str,
    lat: float,
    lon: float,
    radius: int,
    min_price: float | None,
    max_price: float | None,
    limit: int,
) -> SourceResult:
    """Search OfferUp local pickup listings via Next.js __NEXT_DATA__."""
    params: dict[str, str | int | float] = {
        "q": query,
        "lat": lat,
        "lon": lon,
        "radius": radius,
        "delivery_param": "p",
    }
    if min_price is not None:
        params["price_min"] = int(min_price)
    if max_price is not None:
        params["price_max"] = int(max_price)

    url = "https://offerup.com/search?" + urllib.parse.urlencode(params)
    try:
        body = fetch_html(url)
    except (urllib.error.URLError, TimeoutError) as exc:
        return SourceResult(
            source="OfferUp Local Pickup",
            listings=[],
            notice=f"[UNVERIFIED] HTTP error fetching OfferUp ({exc}).",
            search_url=url,
        )

    match = re.search(
        r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', body, re.S
    )
    if not match:
        return SourceResult(
            source="OfferUp Local Pickup",
            listings=[],
            notice="[UNVERIFIED / BROWSER REQUIRED] OfferUp SSR payload missing.",
            search_url=url,
        )

    try:
        data = json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        return SourceResult(
            source="OfferUp Local Pickup",
            listings=[],
            notice=f"[UNVERIFIED] Failed to parse OfferUp JSON ({exc}).",
            search_url=url,
        )

    tiles = (
        data.get("props", {})
        .get("pageProps", {})
        .get("searchFeedResponse", {})
        .get("looseTiles", [])
    )
    seen: set[str] = set()
    listings: list[UsedListing] = []
    for tile in tiles:
        # Skip display ads and promoted seller ads to surface organic local deals.
        if tile.get("__typename") != "ModularFeedTileListing":
            continue
        item = tile.get("listing")
        if not isinstance(item, dict):
            continue
        listing_id = item.get("listingId")
        if not listing_id or listing_id in seen:
            continue
        seen.add(listing_id)
        price_val = parse_price(str(item.get("price") or ""))
        price_text = f"${price_val:,.0f}" if price_val is not None else "Unlisted"
        listings.append(
            UsedListing(
                source="OfferUp",
                title=str(item.get("title") or "Untitled").strip(),
                price=price_val,
                price_text=price_text,
                location=str(item.get("locationName") or "Local").strip(),
                url=f"https://offerup.com/item/detail/{listing_id}",
                condition=item.get("conditionText"),
            )
        )

    filtered = filter_by_price(listings, min_price, max_price)
    filtered.sort(key=lambda x: (x.price is None, x.price or 0.0))
    return SourceResult(
        source="OfferUp Local Pickup",
        listings=filtered[:limit],
        search_url=url,
    )


def build_facebook_result(
    query: str,
    min_price: float | None,
    max_price: float | None,
) -> SourceResult:
    """Build a pre-filtered Oceanside Facebook Marketplace URL for Chrome."""
    params: dict[str, str | int] = {"query": query, "exact": "false"}
    if min_price is not None:
        params["minPrice"] = int(min_price)
    if max_price is not None:
        params["maxPrice"] = int(max_price)
    url = (
        "https://www.facebook.com/marketplace/oceanside/search?"
        + urllib.parse.urlencode(params)
    )
    return SourceResult(
        source="Facebook Marketplace (Oceanside)",
        listings=[],
        notice="[UNVERIFIED / BROWSER REQUIRED] Open in signed-in Chrome via chrome-devtools-mcp.",
        search_url=url,
    )


def format_markdown(results: list[SourceResult]) -> str:
    """Render mobile-friendly stacked Markdown output."""
    lines: list[str] = []
    for res in results:
        lines.append(f"**{res.source} — {len(res.listings)} listing(s)**")
        if res.notice:
            lines.append(res.notice)
            if res.search_url:
                lines.append(f"- Search URL: {res.search_url}")
            lines.append("")
            continue
        if not res.listings:
            lines.append("No listings matched the current filters.")
            if res.search_url:
                lines.append(f"- Search URL: {res.search_url}")
            lines.append("")
            continue
        for item in res.listings:
            cond = f" · {item.condition}" if item.condition else ""
            lines.append(
                f"- **{item.price_text}** — {item.title} ({item.location}{cond})"
            )
            lines.append(f"  {item.url}")
        lines.append("")
    return "\n".join(lines).rstrip()


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    cfg = load_config()
    home = cfg["home_area"]

    parser = argparse.ArgumentParser(
        description="Search local used marketplaces around Oceanside / North SD."
    )
    parser.add_argument("--query", required=True, help="Search keywords.")
    parser.add_argument("--min-price", type=float, default=None, help="Min USD.")
    parser.add_argument("--max-price", type=float, default=None, help="Max USD.")
    parser.add_argument(
        "--radius",
        type=int,
        default=int(home["default_radius_miles"]),
        help="Search radius in miles (default: 15).",
    )
    parser.add_argument(
        "--postal",
        default=str(home["postal_code"]),
        help="ZIP code for Craigslist (default: 92054).",
    )
    parser.add_argument(
        "--source",
        action="append",
        choices=("craigslist", "offerup", "fb", "all"),
        help="Marketplace to query (repeatable; default: all).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Max listings per source (default: 10).",
    )
    parser.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format (default: md).",
    )
    args = parser.parse_args(argv)

    selected = (
        ["craigslist", "offerup", "fb"]
        if not args.source or "all" in args.source
        else args.source
    )

    results: list[SourceResult] = []
    if "craigslist" in selected:
        results.append(
            search_craigslist(
                args.query,
                args.postal,
                args.radius,
                args.min_price,
                args.max_price,
                args.limit,
            )
        )
    if "offerup" in selected:
        results.append(
            search_offerup(
                args.query,
                float(home["lat"]),
                float(home["lon"]),
                args.radius,
                args.min_price,
                args.max_price,
                args.limit,
            )
        )
    if "fb" in selected:
        results.append(
            build_facebook_result(args.query, args.min_price, args.max_price)
        )

    if args.format == "json":
        print(json.dumps([asdict(r) for r in results], indent=2))
    else:
        print(format_markdown(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
