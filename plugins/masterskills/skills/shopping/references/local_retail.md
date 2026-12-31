# New Retail & Local Costco Mode

Use this playbook when Nick wants to buy new products, compare retailers, or check local Costco pricing and bundles.

## 1. Independent Product-Quality Research

Identify best-in-class products before hunting prices:

- **Sources:** Use `search_web` and `firecrawl-local` (`http://localhost:3002`) across Wirecutter, RTINGS, Consumer Reports, and Reddit (`r/BuyItForLife`, category subs).
- **Exact SKUs:** Record exact model numbers, capacities, and pack sizes so price comparisons match identical items (or explicitly flag model differences and 1P vs 3P sellers).

## 2. Multi-Retailer Live Price Discovery

Check live prices across relevant retailers (Costco, Amazon, Target, Walmart, Best Buy, manufacturer direct, Home Depot, etc.):

- **Primary sources only:** Use the seller's own product page and live checkout/cart up to (never submitting) payment. Third-party deal blogs are leads, never final figures.
- **Live fetch order:**
  - Use Antigravity's built-in **`browser` subagent** (connected to default Chrome) for **Costco.com, Amazon, Best Buy, Target, and Walmart** (headless scrapers hit Akamai/CAPTCHA walls on these sites).
  - **Swarm rule:** Swarm workers do not have the interactive `browser` subagent exposed; run live retailer tabs from the coordinator session and delegate review research (`search_web` / `firecrawl-local`) and `compare_offers.py` math to workers.
  - Use **`firecrawl-local`** (`http://localhost:3002`, v2) for direct manufacturer stores (`store.google.com`) and un-gated review sites.
  - **Home Depot** Akamai-blocks automated fetches; flag as `UNVERIFIED` with its direct search URL or local store phone (never bypass anti-bot gates).
  - **Tab cleanup:** Close every tab opened during verification before delivering the final verdict.
- **Amazon price-history check (anti-inflation):** Before calling any Amazon price a real discount, verify price history via **Keepa**, **CamelCamelCamel**, or **Amazon/Alexa price history** against the 90-day average and all-time low (ATL). Flag inflated list prices explicitly or mark `UNVERIFIED price history` if blocked.
- **Full cost & dates:** Capture base price, instant savings/coupons, promo end dates, shipping, tax, and card/membership perks.

## 3. Costco Check (Aligned with `costco-shopping-deals.md`)

Always check **`costco.com`** for new retail, electronics, household, bulk, or gift purchases. Skip Costco only when the item is clearly non-Costco (used local, handmade artisan, specialty niche) and note why in one line.

- **Online vs warehouse pricing:** `costco.com` prices often include shipping & handling markup over in-warehouse floor prices.
- **In-warehouse `.97` clearance & floor stock:** Warehouse inventory is native-app only (mobile web does not expose it). For a quick live stock check, have Nick check the **Warehouse** tab in his Costco phone app (takes ~10 seconds) or call the local Administrative Office with the Costco item number (see [local_costco_warehouses.json](local_costco_warehouses.json)):
  - **Costco San Marcos (`#1080`, 7.75% tax):** `(760) 871-6867`, 725 Center Drive, San Marcos, CA 92069
  - **Costco Business Center San Marcos (`#1581`, 7.75% tax):** `(760) 410-5681`, 150 S. Bent Ave, San Marcos, CA 92078
  - **Costco Vista (`#124`, 8.25% tax):** `(760) 631-7255`, 1755 Hacienda Dr, Vista, CA 92081
- **Same-Day fallback:** `https://sameday.costco.com` confirms Instacart-backed local warehouse availability (flag that Same-Day carries markup over warehouse floor prices).

## 4. Deterministic Checkout Math

Pass all verified offers into `compare_offers.py` with the exact local tax preset (`san-marcos` = `7.75%`, `oceanside`/`vista` = `8.25%`):

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py offers.json --tax-preset oceanside --card-reward-pct 2.0 --costco-exec --format md
```

- **Flags:** `[input.json|-]`, `--tax-preset oceanside|vista|san-marcos|ca-base|exempt`, `--tax-rate FLOAT`, `--costco-exec` (2% pre-tax Executive reward), `--card-reward-pct FLOAT` (applied to charged total incl. tax & shipping), `--sort landed|net|unit` (default: `landed`), `--format md|json`.
