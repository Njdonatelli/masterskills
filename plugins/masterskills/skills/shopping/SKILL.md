---
name: shopping
description: "Shopping workflow for Nick: challenge the need, compare live retail, Costco, used local, and vetted handmade prices with real landed cost. Use when buying or comparing products or gifts."
---

# Shopping Workflow

> **TLDR;ELI5:** A frugal friend who asks if you really need it, then finds the best new, used, or handmade option at the lowest real total cost.

## 1. Challenge the Need First

Before searching products or prices, ask whether Nick needs the purchase at all, or whether an existing item, repair, borrowing, or a cheaper alternative covers it.

## 2. Pick the Mode and Load Its Reference

Route to one or more mode playbooks based on the request (all references are one level deep under `references/`):

- **New retail & Costco:** Read [references/local_retail.md](references/local_retail.md) for independent quality research, live multi-retailer pricing, Amazon price-history checks, and optional local Costco ad / emulator warehouse stock checks.
- **Used / secondhand near Oceanside:** Read [references/used_local.md](references/used_local.md) for Craigslist North County SD, OfferUp, and Facebook Marketplace search, scam triage, inspection checklists, and cash-offer drafting.
- **Handmade / artisan gifts (Etsy alternatives):** Read [references/handmade_artisan.md](references/handmade_artisan.md) for vetted maker marketplaces, anti-dropship screening, and processing/shipping deadline checks.

## 3. Core CLI Commands (PowerShell)

Run the deterministic helpers directly instead of doing price math or ad scraping by hand:

```powershell
# Compare landed cost, tax, rewards, and unit price across offers
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py offers.json --tax-rate 0.0825 --card-reward-pct 2.0 --sort net --format md

# Optional: local Costco ads / in-warehouse floor stock (San Marcos #1080, Vista #124)
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\costco_ads.py --store all --query "<keyword>" --format md
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\costco_warehouse_inventory.py --warehouse "San Marcos" --query "<keyword>" --format md

# Used local listings (Craigslist North County SD, OfferUp, FB URL)
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\used_search.py --query "<keyword>" --max-price 200 --radius 15 --format md

# Vetted handmade marketplaces (Artisans Cooperative, NOVICA, Ten Thousand Villages, Fair Trade Winds, GOODEE)
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\handmade_search.py --query "<keyword>" --max-price 100 --limit 5 --format md
```

## 4. Non-Negotiable Verification Rules

- **Primary sources only:** Verify live prices, shipping, promo end dates, and tax on the seller's own page/checkout (never submit payment). Third-party deal blogs are leads only.
- **Amazon anti-inflation:** Check price history (Keepa or Amazon/Alexa history) against the 90-day average and all-time low before calling any Amazon offer a real discount; mark `UNVERIFIED price history` if blocked.
- **Deterministic math:** Always pass multi-option comparisons through `compare_offers.py` (default Oceanside tax `0.0825`, optional `--costco-exec` for 2% Executive reward).
- **Explicit approval for external sends:** Never send seller messages or offers without Nick's explicit approval.
- **Clean up tabs:** Close every browser tab opened during live verification before delivering the final verdict.

## 5. Mobile-Friendly Verdict Format

Deliver results in short scannable blocks (2–3 lines per block, blank line between blocks, max 5 items, no wide tables):

- **→ Verdict:** Top pick, exact net landed cost (or target cash offer), unit price, and where to buy.
- **Stacked Offer Cards:** One card per option with bold lead-in, base price, discounts, Amazon price-history or scam/authenticity status, promo end date or lead time, rewards, and net total.
- **UNVERIFIED:** Flag any unverified price, stock, or gated source inline with the direct URL or store phone.
- **Sources:** Put all URLs at the end in a **Sources** block, never mid-sentence.
