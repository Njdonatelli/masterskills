# Used / Secondhand Local Mode (Oceanside / North County SD)

Use this playbook when Nick wants to buy used, secondhand, or locally listed items on Craigslist, OfferUp, or Facebook Marketplace. (Costco check is skipped in used-only mode except as a new-price anchor; note this in one line.)

## 1. Set a New-Price Anchor

- Check the current verified street/sale price new (including `costco.com` when applicable) before evaluating used listings.
- General target for used goods: **<= 50 to 65% of current new street price** unless brand-new-in-box, commercial-grade, or high-resale (e.g., Apple, Honda, Leica, solid wood).

## 2. Live Local Marketplace Discovery (No Custom Scrapers)

Use the pre-filtered North County SD (`92054`, 15-mile radius) URL templates in [local_marketplaces.json](local_marketplaces.json):

- **Craigslist North SD:** `https://sandiego.craigslist.org/search/nsd/sss?query=<q>&postal=92054&search_distance=15&min_price=<min>&max_price=<max>` (always set a sensible `min_price`, e.g., `$10+`, to filter out `$0`/`$1` freebie and spam placeholders).
- **OfferUp Local Pickup:** `https://offerup.com/search?q=<q>&lat=33.1959&lon=-117.3795&radius=15&delivery_param=p&price_min=<min>&price_max=<max>`.
- **Facebook Marketplace (Oceanside):** `https://www.facebook.com/marketplace/oceanside/search?query=<q>&exact=false&minPrice=<min>&maxPrice=<max>`.
- **How to inspect:** Open the pre-filtered URLs via Antigravity's built-in `browser` subagent (connected signed-in Chrome) or hand the clean pre-filtered links directly to Nick for a 30-second mobile scan. Never bypass login walls or CAPTCHAs; close all opened browser tabs when done.
- **Ongoing 24/7 watchlists:** Only if Nick explicitly wants automated alerts for a rare item, recommend `BoPeng/ai-marketplace-monitor` (AGPL-3.0) or `dgtlmoon/changedetection.io` (Apache-2.0) rather than writing a one-off scraper.

## 3. Scam & Red-Flag Triage

Screen every candidate before recommending it. Flag any listing with:

- **Pricing trap:** >60% below typical used market value with vague copy ("moving sale must go today").
- **Off-platform / payment bait:** Requests for Zelle, Venmo, Cash App deposits to "hold" an item, or "text my cousin at [number]."
- **Listing anomalies:** Stock manufacturer photos only, newly created seller profile with zero ratings, shipping-only on a heavy local item, or mismatched model/serial details.

## 4. Used vs. New Total-Cost Check

Compare the top used candidates against the cheapest verified new price in `compare_offers.py`:

- Mark private-party cash listings with **`"private_party": true`** (automatically applies **0% sales tax** and **0% credit card rewards**).
- Add **`"drive_cost"`** for round-trip fuel/time, missing accessories, or needed consumables (batteries, filters, blades), and note lack of warranty in `"notes"`.

## 5. Inspection Checklist & Negotiation Draft

For the top 1 to 2 picks, include:

- **3 to 5 item-specific physical checks** at pickup (e.g., power-on test, battery cycle count, frame cracks, serial/IMEI check, model sticker match).
- **Short cash-pickup message** (1 to 2 sentences): polite, specific pickup window, cash in hand, and a grounded counter-offer (typically **15 to 25% below asking** if listed >3 days or priced near new). Never send messages without Nick's explicit approval.
