# Used / Secondhand Local Mode (Oceanside / North County SD)

Use this playbook when Nick wants to buy used, secondhand, or locally listed items on Craigslist, OfferUp, or Facebook Marketplace.

## 1. Set a New-Price Anchor

- Check the current street/sale price new (including Costco via [local_retail.md](local_retail.md)) before evaluating used listings.
- General target for used goods: **<= 50–65% of current new street price** unless brand-new-in-box, commercial-grade, or high-resale (e.g., Apple, Honda, Leica, solid wood).

## 2. Live Local Marketplace Search

Run `used_search.py` to pull live **Craigslist North County SD** (`nsd`, ZIP `92054`) and **OfferUp** (Oceanside local pickup) listings plus the pre-filtered **Facebook Marketplace** URL (see [local_marketplaces.json](local_marketplaces.json)):

```powershell
python C:\Users\nicol\.gemini\config\skills\shopping\scripts\used_search.py --query "<keyword>" --max-price 200 --radius 15 --format md
```

- **Flags:** `--query TEXT` (required), `--min-price FLOAT`, `--max-price FLOAT`, `--radius INT` (miles, default `15`), `--postal 92054`, `--source craigslist|offerup|fb|all` (default `all`), `--limit 10`, `--format md|json`.
- **Facebook Marketplace:** Always requires a signed-in residential browser session. Open the printed Facebook Marketplace URL via connected Chrome or a `browser` subagent — never attempt to bypass login walls or CAPTCHAs.
- **Ongoing watch alerts:** If Nick wants 24/7 monitoring for rare items, recommend `BoPeng/ai-marketplace-monitor` (`pip install ai-marketplace-monitor`) for Facebook Marketplace or a scheduled run of `used_search.py`.

## 3. Scam & Red-Flag Triage

Screen every candidate before recommending it. Flag any listing with:

- **Pricing trap:** >60% below typical used market value with vague copy ("moving sale must go today").
- **Off-platform / payment bait:** Requests for Zelle, Venmo, Cash App deposits to "hold" an item, or "text my cousin at [number]."
- **Listing anomalies:** Stock manufacturer photos only, newly created seller profile with zero ratings, shipping-only on a heavy local item, or mismatched model/serial details.

## 4. Used vs. New Total-Cost Check

Compare the best used candidates against the cheapest verified new price:

- Include **drive distance/time**, missing accessories, consumables (batteries, filters, blades), and lack of warranty.
- Pass multi-option math (especially used vs. Costco/retail with tax and rewards) to `C:\Users\nicol\.gemini\config\skills\shopping\scripts\compare_offers.py`.

## 5. Inspection Checklist & Negotiation Draft

For the top 1–2 picks, include:

- **3–5 item-specific physical checks** to perform at pickup (e.g., power-on test, battery cycle count, frame cracks, serial/IMEI check, model sticker match).
- **Short cash-pickup message** (1–2 sentences): polite, specific pickup window, cash in hand, and a grounded counter-offer (typically **15–25% below asking** if listed >3 days or priced near new). Never send messages without Nick's explicit approval.
