# New Retail & Local Costco Mode

Use this playbook when Nick wants to buy new products, compare retailers, or check local Costco savings and warehouse stock.

## 1. Independent Product-Quality Research

Identify best-in-class products before hunting prices:

- **Sources:** Use `search_web` and `firecrawl-local` (`http://localhost:3002`) across Wirecutter, RTINGS, Consumer Reports, and Reddit (`r/BuyItForLife`, category subs).
- **Exact SKUs:** Record exact model numbers, capacities, and pack sizes so price comparisons match identical items (or explicitly flag model differences).

## 2. Multi-Retailer Live Price Discovery

Check live prices across relevant retailers (Costco, Amazon, Target, Walmart, Best Buy, Home Depot, etc.):

- **Primary sources only:** Use the seller's own product page and live checkout/cart up to (never submitting) payment. Third-party deal blogs are leads, not final prices.
- **Browser / fetch order (verified 2026-11-27):**
  - Use Antigravity's built-in **`browser` subagent** (connected to default Chrome; or `chrome-devtools-mcp` only in projects where it is explicitly enabled) directly for **Best Buy, Target, Walmart, and Amazon** (`firecrawl-local` gets Akamai/CAPTCHA-blocked or times out on all four).
  - **Swarm rule:** Swarm workers do **not** have the interactive `browser` / `chrome-devtools-mcp` session exposed — never delegate Best Buy, Target, Walmart, or Amazon live fetches to a swarm worker; run those tabs from the coordinator/main session and delegate Google Store (`firecrawl-local`), `compare_offers.py`, and optional Costco CLI checks to workers.
  - Use **`firecrawl-local`** (`http://localhost:3002`) for direct manufacturer stores (`store.google.com`) and un-gated sites.
  - **Home Depot** Akamai-blocks both `firecrawl-local` and browser automation; flag as `UNVERIFIED` with its direct search URL or local store phone (never bypass anti-bot gates).
  - **Tab cleanup:** Track every opened tab (`new_page`) and close all of them (`close_page`) before delivering the final verdict.
- **Amazon price-history check (anti-inflation):** Before calling any Amazon price a real discount, check its price history via **Keepa**, **Amazon/Alexa price history**, or another tracker to rule out pre-discount price inflation (artificial savings). Compare the live price against the 90-day average and all-time low (ATL); flag inflated list prices explicitly or mark `UNVERIFIED price history` if a tracker is blocked/unavailable (never bypass anti-bot gates).
- **Full cost & dates:** Capture base price, instant savings/coupons, promo end dates, shipping, tax, and membership/card perks.

## 3. Optional Local Costco & Ad Catalog Check

Costco is **not** required. Check `costco.com` or local San Diego North County warehouse ads (**San Marcos `#1080`**, **San Marcos Business Center `#1581`**, **Vista `#124`**) when Nick asks or the item is a clear Costco fit (see [local_costco_warehouses.json](local_costco_warehouses.json) and [costco_ad_sources.md](costco_ad_sources.md)):

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\costco_ads.py --store all --query "<keyword>" --format md
```

- **Flags:** `--store san-marcos|san-marcos-business|vista|costco-online|all`, `--query KEYWORD`, `--refresh`, `--format md|json`, `--list-stores`.
- **Browser fallback:** If `costco_ads.py` flags `[UNVERIFIED / BROWSER REQUIRED]` (e.g., Business Center `#1581` or image-only circular prices), open the printed URL in Chrome to verify the live price and promo end date.
- **In-Warehouse Inventory (Costco Mobile App Emulator):** Chrome mobile emulation does **not** expose Costco's **Warehouse** tab (native-app only). Run the headless Android emulator script to check live physical floor stock and warehouse-only `.97` pricing at **San Marcos (`#1080`)** or **Vista (`#124`)** (no Costco login required):

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\costco_warehouse_inventory.py --warehouse "San Marcos" --query "<keyword>" --format md
```

- **Flags:** `--warehouse "San Marcos"|"Vista"|"Carlsbad"`, `--query KEYWORD`, `--avd medium_phone`, `--format md|json`, `--stop-emulator`. Never touch Nick's physical phone over ADB unless he explicitly asks. Fallback if emulator is unavailable: `sameday.costco.com` (noting Same-Day markup) or warehouse phone (`costco_ad_sources.md` §4).

## 4. Deterministic Landed-Cost Math

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py offers.json --tax-rate 0.0825 --card-reward-pct 2.0 --sort net --format md
```

- **Flags:** `[input.json|-]`, `--tax-rate 0.0825`, `--costco-exec` (optional 2% Costco Executive reward), `--card-reward-pct 0.0`, `--sort net|landed|unit`, `--format md|json`.
