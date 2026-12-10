---
name: local-shopping
description: "Local shopping workflow for Nick: challenge need, research top products, check live multi-retailer prices, and compute landed cost."
---

# Local Shopping Workflow

Follow this workflow whenever Nick asks for shopping help, product recommendations, or price comparisons.

## 1. Challenge the Need First

Before researching products or prices, ask whether Nick needs the purchase at all, or whether an existing item, repair, or cheaper alternative covers the need.

## 2. Independent Product-Quality Research

Identify the best-in-class products before hunting prices:

- **Sources:** Use `search_web` and `firecrawl-local` (`http://localhost:3002`) across Wirecutter, RTINGS, Consumer Reports, and Reddit (`r/BuyItForLife`, category subs).
- **Exact SKUs:** Record exact model numbers, capacities, and pack sizes so price comparisons match identical items (or explicitly flag model differences).

## 3. Multi-Retailer Live Price Discovery

Check live prices across relevant retailers (Costco, Amazon, Target, Walmart, Best Buy, Home Depot, etc.):

- **Primary sources only:** Use the seller's own product page and live checkout/cart up to (never submitting) payment. Third-party deal blogs are leads, not final prices.
- **Tool order (verified 2026-11-27):**
  - Use **`chrome-devtools-mcp`** (live connected Chrome) directly for **Best Buy, Target, Walmart, and Amazon** (`firecrawl-local` gets Akamai/CAPTCHA-blocked or times out on all four).
  - **Swarm rule:** Swarm workers do **not** have `chrome-devtools-mcp` exposed—never delegate Best Buy, Target, Walmart, or Amazon live fetches to a swarm worker; run those tabs from the coordinator/main session and delegate Google Store (`firecrawl-local`), `compare_offers.py`, and any optional Costco CLI checks to workers.
  - Use **`firecrawl-local`** (`http://localhost:3002`) for direct manufacturer stores (`store.google.com`) and un-gated sites.
  - **Home Depot** Akamai-blocks both `firecrawl-local` and `chrome-devtools-mcp`; flag as `UNVERIFIED` with its direct search URL or local store phone (never bypass anti-bot gates).
  - **Tab cleanup:** Track every tab opened via `chrome-devtools-mcp` (`new_page`) and close all of them with `close_page` before delivering the final verdict.
- **Amazon price-history check (anti-inflation):** Before calling any Amazon price a real discount, check its price history via **Keepa**, **Amazon/Alexa price history**, or another tracker to rule out pre-discount price inflation (artificial savings). Compare the live price against the 90-day average and all-time low (ATL); flag inflated list prices explicitly or mark `UNVERIFIED price history` if a tracker is blocked/unavailable (never bypass anti-bot gates).
- **Full cost & dates:** Capture base price, instant savings/coupons, promo end dates, shipping, tax, and membership/card perks.

## 4. Optional Local Costco & Ad Catalog Check

Costco is **not** required. Only check `costco.com` or local San Diego North County warehouse ads (**San Marcos `#1080`**, **San Marcos Business Center `#1581`**, **Vista `#124`**) when Nick asks or the item is a clear Costco fit (see [local_costco_warehouses.json](file:///C:/Users/nicol/.gemini/config/skills/local-shopping/references/local_costco_warehouses.json) and [costco_ad_sources.md](file:///C:/Users/nicol/.gemini/config/skills/local-shopping/references/costco_ad_sources.md)):

```powershell
python C:\Users\nicol\.gemini\config\skills\local-shopping\scripts\costco_ads.py --store all --query "<keyword>" --format md
```

- **Flags:** `--store san-marcos|san-marcos-business|vista|costco-online|all`, `--query KEYWORD`, `--refresh`, `--format md|json`, `--list-stores`.
- **Browser fallback:** If `costco_ads.py` flags `[UNVERIFIED / BROWSER REQUIRED]` (e.g., Business Center `#1581` or image-only circular prices), open the printed URL in `chrome-devtools-mcp` to verify the live price and promo end date.
- **In-Warehouse Inventory (Costco Mobile App Emulator):** Chrome mobile emulation does **not** expose Costco's **Warehouse** tab (it is native-app only). Run the headless Android emulator script to check live physical floor stock and warehouse-only `.97` pricing at **San Marcos (`#1080`)** or **Vista (`#124`)** (no Costco login required for Warehouse Inventory search!):

```powershell
python C:\Users\nicol\.gemini\config\skills\local-shopping\scripts\costco_warehouse_inventory.py --warehouse "San Marcos" --query "<keyword>" --format md
```

  - **Flags:** `--warehouse "San Marcos"|"Vista"|"Carlsbad"`, `--query KEYWORD`, `--avd medium_phone`, `--format md|json`, `--stop-emulator`. Never touch Nick's physical phone over ADB unless he explicitly asks. Fallback if emulator is unavailable: `sameday.costco.com` (noting Same-Day markup) or warehouse phone (`costco_ad_sources.md` §4).

## 5. Deterministic Landed-Cost & Unit-Price Math

Never do non-trivial price, tax, reward, or unit-price math in your head. Pipe or pass a JSON offer list to `compare_offers.py`:

```powershell
python C:\Users\nicol\.gemini\config\skills\local-shopping\scripts\compare_offers.py offers.json --tax-rate 0.0825 --card-reward-pct 2.0 --sort net --format md
```

- **Flags:** `[input.json|-]`, `--tax-rate 0.0825`, `--costco-exec` (optional 2% Costco Executive reward), `--card-reward-pct 0.0`, `--sort net|landed|unit`, `--format md|json`.

## 6. Mobile-Friendly Final Verdict Format

Format the final reply for Nick's phone screen (2–3 short lines per block, blank line between blocks, max 5 list items, no wide tables):

- **→ Verdict:** Top pick, exact net landed cost, unit price, and where to buy.
- **Stacked Offer Cards:** One card per option with bold lead-in, base price, discounts, price-history check for Amazon (`vs 90d avg/ATL`, `INFLATED LIST`, or `UNVERIFIED price history`), promo end date, rewards, and net total.
- **UNVERIFIED:** List any unverified prices/stock inline with `UNVERIFIED` and the cheapest way to verify (URL or store phone).
- **Sources:** Put all URLs at the end in a **Sources** block, never mid-sentence.
