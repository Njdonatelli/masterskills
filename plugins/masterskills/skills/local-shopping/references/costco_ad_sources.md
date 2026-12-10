# Costco Local Ad & Savings Sources (Verified 2026-11-27)

## Target Warehouses
- **Costco San Marcos (#1080):** 725 Center Drive, San Marcos, CA 92069-3536
- **Costco Business Center San Marcos (#1581):** 150 S. Bent Ave, San Marcos, CA 92078-1202
- **Costco Vista (#124):** 1755 Hacienda Dr, Vista, CA 92081

## Verified Live Endpoints & Scrape Mechanics

### 1. Flipp Backend API (Best for Fast Structured Flyer Discovery)
- **URL:** `https://backflipp.wishabi.com/flipp/flyers?locale=en-us&postal_code=92069` (or `92081` for Vista)
- **Status:** HTTP 200, no auth, no bot-gate observed (tested 2026-11-27).
- **Flyer Items Endpoint:** `https://backflipp.wishabi.com/flipp/flyers/<flyer_id>?locale=en-us`
- **Live Sample (Nov 2026):**
  - Flyer `8251356` (`Costco Flyer`, valid `2026-11-27` to `2026-11-29`, 183 items): e.g. *Marc New York Women's Athleisure Quarter Zip*, *Flexsteel Flex 6-seat Sectional*.
  - Flyer `8237350` (`Costco CP Grocery`, valid `2026-11-23` to `2026-11-29`).
- **Caveat:** Flipp's Costco flyer items populate `name` and image/banner fields, but `current_price` and `price_text` are often `null` because Costco's circular tiles embed pricing in images/banners.

### 2. Costco.com Member-Only Warehouse Savings (Standard Warehouses #1080, #124)
- **URL:** `https://www.costco.com/warehouse-savings.html`
- **Status:** HTTP 200 (~3.7 MB HTML, title `Member-Only Warehouse Savings`) with standard `User-Agent` header (tested 2026-11-27).
- **Mechanics:** Server-rendered / hydrated HTML (does not use `__NEXT_DATA__`). Use HTML parsing or Firecrawl/browser rendering if JS-hydrated sections are needed.
- **Note:** Online prices on Costco.com may be higher than in-warehouse prices due to shipping & handling.

### 3. Costco Business Delivery Savings Event (San Marcos Business Center #1581)
- **URL:** `https://www.costcobusinessdelivery.com/savings-event.html`
- **Status:** HTTP 200 (~2.19 MB HTML, title `Savings Event | Costco`) with standard `User-Agent` header (tested 2026-11-27).
- **Mechanics:** Set delivery ZIP to `92078` / `92069` in browser/session for local stock and pricing.
- **Fallback:** `https://www.costcobusinessdelivery.com/` -> Savings Event / Savings Book.

## November 2026 Promotional Windows
- **Nov 16 – Dec 20, 2026:** Holiday / Black Friday-adjacent Member-Only Savings Book.
- **Nov 16 – Nov 30, 2026:** Concurrent Holiday Savings (grocery, hosting, seasonal).

### 4. In-Warehouse Inventory & Floor Pricing (Costco Android App — Warehouse Tab)
- **Why Chrome mobile emulation fails (verified 2026-11-27):** Emulating a mobile viewport/UA (`390x844`, iPhone Safari) on `costco.com` only renders responsive desktop web with **no Warehouse Inventory tab** (it explicitly tells users to *"Download the Costco app to search warehouse inventory"*). `refinement=buyInWarehouse=true` only filters items already listed online, and warehouse pages (`/w/-/ca/san-marcos/1080`, `/w/-/ca/vista/124`) only show hours/services/phone.
- **Automated headless Warehouse Inventory CLI (verified live 2026-11-27):**
  - **Command:** `python C:\Users\nicol\.gemini\config\skills\local-shopping\scripts\costco_warehouse_inventory.py --warehouse "San Marcos" --query "<keyword>" --format md`
  - **Supported warehouses:** `"San Marcos"` (`#1080`), `"San Marcos Bus Ctr"` (`#1581`), `"Vista"` (`#124`), `"Carlsbad"`. Pass `--stop-emulator` on the final query to shut down the headless AVD cleanly.
  - **No Costco login required:** The Costco Android app's **Warehouse → Search Warehouse Inventory** tab works completely headless inside `medium_phone` (Android 16 Play Store AVD, AEHD v2.2+) without signing in to a Costco membership account—returning live product titles, Costco item numbers, exact `.97` clearance & instant-savings floor prices, and `In Stock` / `Low Stock` / `Out of Stock` status.
  - **Visible window rule (if manual sign-in is ever needed):** `run_command` hides GUI windows; launch `C:\Users\nicol\AppData\Local\Android\Sdk\emulator\emulator.exe` with `args: ["-avd", "medium_phone"]` via `windows-mcp` `App` (`mode: "launch_executable"`), and switch Windows App (RDP) to **Mouse pointer mode** because Qt ignores RDP touch events.
- **Web / Phone Fallback (if emulator is unavailable):**
  - `https://sameday.costco.com` (Instacart-backed local warehouse availability; prices carry Same-Day markup over floor prices).
  - Direct warehouse phone: San Marcos `#1080` `(760) 871-6867`, Vista `#124` `(760) 631-7255`, San Marcos Business Center `#1581` `(760) 410-5681` (ask Administrative Office for item-number stock check).
