---
name: handmade-shopping
description: "Search vetted handmade and artisan marketplaces like Etsy (Artisans Cooperative, NOVICA, Uncommon Goods, MakerPlace, Fair Trade shops), screen out dropshippers, and verify total landed cost."
---

# Handmade Shopping Workflow (Etsy Alternatives)

Follow this 5-step workflow whenever Nick wants handmade, artisan, maker-crafted, or unique gifts from Etsy-like marketplaces without dropshipped mass-market junk.

## 1. Challenge the Need & Clarify Constraints

- **Challenge first:** Ask whether Nick needs a new purchase, or whether an existing item or cheaper local option covers it.
- **Lock constraints:** Capture budget cap, hard deadline (handmade items often need 3–10 business days for making + shipping), recipient hard "no"s (fragrance-free, sensitive skin, no clutter, materials), and whether US-only shipping is required.

## 2. Live Multi-Marketplace Search

Run `handmade_search.py` to pull live listings across **5 vetted handmade marketplaces** (**Artisans Cooperative**, **NOVICA**, **Ten Thousand Villages**, **Fair Trade Winds**, **GOODEE**) and emit pre-filtered URLs for browser-rendered marketplaces (**Uncommon Goods**, **Michaels MakerPlace**, **Folksy**, plus optional `--include-etsy` baseline):

```powershell
python C:\Users\nicol\.gemini\config\skills\handmade-shopping\scripts\handmade_search.py --query "<keyword>" --max-price 100 --limit 5 --format md
```

- **Flags:** `--query TEXT` (required), `--min-price FLOAT`, `--max-price FLOAT`, `--source all|artisans-coop|novica|ten-thousand-villages|fair-trade-winds|goodee|browser`, `--include-etsy`, `--limit INT`, `--format md|json`.
- **Keyword tip:** Artisans Cooperative uses strict all-word matching (`match=all`); if a multi-word query returns 0 hits there, re-run `--source artisans-coop` with a single core noun (e.g., `"ceramic"` or `"scarf"`).
- **Browser-routed sources:** Open the printed **Uncommon Goods**, **Michaels MakerPlace**, **Folksy**, or **Etsy** URLs in `chrome-devtools-mcp` (close every opened tab when done). Use `firecrawl-local` (`http://localhost:3002`) only for un-gated direct maker sites. Never bypass anti-bot gates.
- **Dead marketplaces (do not recommend):** **GoImagine** permanently shut down March 23, 2026; **Aftcra** redirects to an unrelated store. See [handmade_marketplaces.json](file:///C:/Users/nicol/.gemini/config/skills/handmade-shopping/references/handmade_marketplaces.json).

## 3. Anti-Dropship & Authenticity Screen

Screen every shortlisted item—especially from **Etsy** or open marketplaces—before recommending it:

- **Maker proof:** Look for a named studio/artisan, process or workshop photos, consistent craft style across the shop, and realistic handmade lead times.
- **Dropship red flags (reject or flag `HIGH RISK`):** Studio-white catalog renders, wildly unrelated product categories in one shop, suspiciously low price with "ships from multiple warehouses" or 2–3 week delivery from overseas, or identical photos found on AliExpress/Temu/Amazon.
- **Shipping & deadline check:** Verify both **processing/making time** and **transit window** on the live product page against Nick's needed-by date.

## 4. Deterministic Landed-Cost Comparison

Never estimate tax, shipping, or discounts in your head. Verify live item price, shipping, and promo end dates on the product/checkout page (never submitting payment), then run `compare_offers.py`:

```powershell
python C:\Users\nicol\.gemini\config\skills\local-shopping\scripts\compare_offers.py offers.json --tax-rate 0.0825 --card-reward-pct 2.0 --sort net --format md
```

- For international makers (e.g., **Folksy** GBP or non-US **NOVICA** hubs), note currency conversion, international shipping fees, and customs/delivery lead time explicitly.

## 5. Mobile-Friendly Verdict Format

Format the final reply for Nick's phone screen (2–3 short lines per block, blank line between blocks, max 5 list items, no wide tables):

- **→ Verdict:** Top handmade pick, maker/marketplace, exact landed cost, and verified arrival window.
- **Top Picks (Stacked Cards):** One card per pick with bold lead-in, marketplace, maker/origin, authenticity status (`Verified Vetted` / `Screened` / `Dropship Risk`), base + shipping + tax = landed total, and lead time.
- **UNVERIFIED:** Flag any unverified browser-gated sources, shipping estimates, or stock inline with the direct URL.
- **Sources:** Put all product and marketplace URLs at the end in a **Sources** block, never mid-sentence.
