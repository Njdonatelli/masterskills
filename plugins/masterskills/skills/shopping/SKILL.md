---
name: shopping
description: "Compare retail, Costco, used landed cost"
---

# Shopping Workflow

> **TLDR;ELI5:** A frugal friend who asks if you really need it, checks live checkout totals on real stores, and runs clean math so you never overpay.

Extends `verified-spend-research` for physical products (retail, Costco, local used, handmade gifts) with attention-kind mobile output. Best ROI on **$100+ purchases** or multi-option comparisons; for small buys under ~$50, keep it lightweight (quick Amazon price-history check + `costco.com` check).

## 1. Challenge the Need First

Before searching products or prices, ask whether Nick needs the purchase at all, or whether an existing item, repair, borrowing, or a cheaper alternative covers it.

## 2. Pick the Mode and Load Its Reference

Route to one or more playbooks under `references/` (zero custom scrapers; delegate live retrieval to Antigravity's built-in `browser` subagent, `firecrawl-local` v2, and `search_web`):

- **New retail & Costco:** Read [references/local_retail.md](references/local_retail.md) for independent quality research, live multi-retailer checkout checks, Amazon anti-inflation price history, and North County Costco rules.
- **Used / secondhand near Oceanside:** Read [references/used_local.md](references/used_local.md) for pre-filtered Craigslist North SD, OfferUp, and Facebook Marketplace URLs, scam triage, inspection checklists, and cash-offer drafting.
- **Handmade / artisan gifts (Etsy alternatives):** Read [references/handmade_artisan.md](references/handmade_artisan.md) for vetted maker marketplaces, anti-dropship screening, and processing/shipping deadline checks.

## 3. Deterministic Checkout Math (PowerShell)

Never estimate tax, shipping, drive cost, or card rewards by hand. Pass verified live numbers through `compare_offers.py` (ranks by **verified checkout landed cost** first, showing delayed rewards separately):

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py offers.json --tax-preset oceanside --card-reward-pct 2.0 --costco-exec --format md
```

- **Tax presets:** `oceanside` (`8.25%`, default), `vista` (`8.25%`), `san-marcos` (`7.75%`, Costco `#1080` / `#1581`), `ca-base` (`7.25%`), `exempt` (`0%`). Per-offer `"tax_preset"` overrides the CLI default.
- **Private-party cash used:** Set `"private_party": true` (or `"channel": "used_private"`) on Craigslist/OfferUp/FB cash offers to enforce **0% sales tax** and **0% card rewards** automatically, and include `"drive_cost"` for pickup fuel/missing accessories.
- **Reward accuracy:** Costco Executive 2% applies to pre-tax subtotal; credit card cash back applies to the full charged total (subtotal + shipping + fees + tax). Delayed cashback sits beside landed cost unless `--sort net` is requested.

## 4. Non-Negotiable Verification Rules

- **Primary sources only:** Verify live prices, shipping, promo end dates, and tax on the seller's own page or checkout (never submit payment or personal data). Third-party deal blogs are leads only.
- **Costco rule alignment:** Always check `costco.com` for new retail, electronics, household, bulk, or gift buys (per `costco-shopping-deals.md`). Skip Costco only for clearly non-Costco categories (used local, handmade artisan, specialty niche) and state why in one line.
- **Amazon anti-inflation:** Check price history (Keepa or Amazon/Alexa price history) against the 90-day average and all-time low before calling any Amazon offer a real discount; mark `UNVERIFIED price history` if blocked (never bypass anti-bot gates).
- **Explicit approval for external sends:** Never send seller messages, offers, or orders without Nick's explicit approval.
- **Clean up tabs:** Close every browser tab opened during live verification before delivering the final verdict.

## 5. Attention-Kind Mobile Verdict Format

Deliver results in short scannable blocks (1 to 3 sentences per block, blank line between blocks, max 5 options, no wide tables):

- **→ Verdict:** Top pick, exact verified checkout landed cost (or target cash offer), delayed rewards beside it, unit price, and where to buy.
- **→ Stacked Offer Cards:** One short block per option with bold lead-in, base price, discounts, tax, Amazon price-history or scam/authenticity status, promo end date or lead time, delayed rewards, and landed total.
- **→ UNVERIFIED:** Flag any unverified price, stock, or bot-gated source inline with the direct URL or store phone.
- **→ Sources:** Put all URLs at the end in a **Sources** block, never mid-sentence.
