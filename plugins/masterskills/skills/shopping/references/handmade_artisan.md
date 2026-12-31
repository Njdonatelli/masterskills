# Handmade & Artisan Gifts Mode (Etsy Alternatives)

Use this playbook when Nick wants handmade, artisan, maker-crafted, or unique gifts from vetted marketplaces without dropshipped mass-market junk. (Costco check is skipped for handmade artisan gifts; note this in one line.)

## 1. Lock Constraints

- Capture budget cap, hard deadline (handmade items often need 3 to 10 business days for making + shipping), recipient hard "no"s (fragrance-free, sensitive skin, no clutter, materials), and whether US-only shipping is required.

## 2. Live Multi-Marketplace Search (No Custom Scrapers)

Use the vetted marketplace URL templates in [handmade_marketplaces.json](handmade_marketplaces.json) with `search_web`, `firecrawl-local` (`http://localhost:3002`), or Antigravity's built-in `browser` subagent:

- **Vetted fair-trade / cooperative US shops:** Ten Thousand Villages, Fair Trade Winds, GOODEE, NOVICA, Artisans Cooperative (note: Artisans Cooperative runs an Anubis bot check on bare HTTP, so open via the `browser` subagent or hand Nick the direct link).
- **Curated browser-rendered shops:** Uncommon Goods, Michaels MakerPlace, Folksy (UK GBP, check US shipping), and optional Etsy baseline (heavy dropshipper screening required).
- **Dead marketplaces (do not recommend):** **GoImagine** permanently shut down March 23, 2026; **Aftcra** redirects to an unrelated storefront (`lucasgift.com`).
- **Tab cleanup:** Close every browser tab opened during verification before delivering the final verdict. Never bypass anti-bot gates.

## 3. Anti-Dropship & Authenticity Screen

Screen every shortlisted item, especially from Etsy or open marketplaces, before recommending it:

- **Maker proof:** Look for a named studio/artisan, process or workshop photos, consistent craft style across the shop, and realistic handmade lead times.
- **Dropship red flags (reject or flag `HIGH RISK`):** Studio-white catalog renders, wildly unrelated product categories in one shop, suspiciously low price with "ships from multiple warehouses" or 2 to 3 week delivery from overseas, or identical photos found on AliExpress/Temu/Amazon.
- **Shipping & deadline check:** Verify both **processing/making time** and **transit window** on the live product page against Nick's needed-by date.

## 4. Deterministic Landed-Cost Comparison

Verify live item price, shipping, and promo end dates on the product/checkout page (never submitting payment), then run `compare_offers.py`:

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py offers.json --tax-preset oceanside --card-reward-pct 2.0 --format md
```

- For international makers (e.g., Folksy GBP or non-US NOVICA hubs), note currency conversion, international shipping fees, and customs/delivery lead time explicitly.
