#!/usr/bin/env python3
"""Query live Costco in-warehouse floor stock and pricing via Android emulator."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

DEFAULT_AVD = "medium_phone"
COSTCO_PKG = "com.costco.app.android"
WAREHOUSE_ZIPS: dict[str, str] = {
    "san marcos": "San Marcos, CA",
    "san marcos bus ctr": "San Marcos, CA",
    "vista": "Vista, CA",
    "carlsbad": "Carlsbad, CA",
}
EMU_EXE = (
    Path(os.environ.get("LOCALAPPDATA", ""))
    / "Android"
    / "Sdk"
    / "emulator"
    / "emulator.exe"
)


@dataclass(frozen=True)
class WarehouseItem:
    """Single item extracted from the Costco app Warehouse Inventory search."""

    warehouse: str
    query: str
    name: str
    item_number: str | None
    price: str | None
    promo: str | None
    stock_status: str | None


def _run(cmd: list[str], timeout: int = 30) -> str:
    """Run a command and return stdout decoded as UTF-8."""
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    return (proc.stdout or "").lstrip("\ufeff")


def _find_emulator_serial() -> str | None:
    """Return the first online emulator serial from adb devices, if any."""
    out = _run(["adb", "devices"])
    for line in out.splitlines():
        m = re.match(r"^(emulator-\d+)\s+device\b", line.strip())
        if m:
            return m.group(1)
    return None


def _ensure_emulator(avd: str, boot_timeout: int = 90) -> tuple[str, subprocess.Popen[bytes] | None]:
    """Return an online booted emulator serial, starting headless AVD if needed."""
    serial = _find_emulator_serial()
    proc: subprocess.Popen[bytes] | None = None
    if serial is None:
        if not EMU_EXE.exists():
            raise RuntimeError(f"Android emulator not found at {EMU_EXE}")
        # Spawn detached headless emulator; AEHD v2.2+ boots in ~15-30s.
        proc = subprocess.Popen(
            [str(EMU_EXE), "-avd", avd, "-no-window", "-no-audio"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    deadline = time.time() + boot_timeout
    while time.time() < deadline:
        serial = _find_emulator_serial()
        if serial:
            booted = _run(["adb", "-s", serial, "shell", "getprop", "sys.boot_completed"]).strip()
            if booted == "1":
                # Pin GPS to San Marcos/Oceanside so local warehouses appear at top of picker
                _run(["adb", "-s", serial, "emu", "geo", "fix", "-117.1661", "33.1434"])
                return serial, proc
        time.sleep(2)
    raise TimeoutError(f"Emulator '{avd}' did not finish booting within {boot_timeout}s")


def _layout(serial: str) -> list[dict[str, Any]]:
    """Fetch UI layout tree from android-cli for the target emulator."""
    raw = _run(["android", "layout", f"--device={serial}"], timeout=30)
    idx = raw.find("[")
    if idx == -1:
        return []
    return json.loads(raw[idx:])


def _walk(nodes: Any) -> list[dict[str, Any]]:
    """Flatten nested layout JSON nodes into a list."""
    flat: list[dict[str, Any]] = []
    if isinstance(nodes, dict):
        flat.append(nodes)
        for key in ("content", "children"):
            for child in nodes.get(key, []) or []:
                flat.extend(_walk(child))
    elif isinstance(nodes, list):
        for item in nodes:
            flat.extend(_walk(item))
    return flat


def _node_label(node: dict[str, Any]) -> str:
    """Combine text and content-desc into a single normalized string."""
    parts = [
        str(node.get("text") or "").strip(),
        str(node.get("content-desc") or "").strip(),
    ]
    return " | ".join(p for p in parts if p).replace("\n", " ")


def _parse_center(center: str | None) -> tuple[int, int] | None:
    """Parse '[x,y]' center coordinates."""
    if not center:
        return None
    m = re.match(r"^\[(-?\d+),(-?\d+)\]$", center.strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))


def _tap(serial: str, x: int, y: int, sleep_s: float = 1.5) -> None:
    """Send an ADB tap and pause briefly for UI transition."""
    _run(["adb", "-s", serial, "shell", "input", "tap", str(x), str(y)])
    if sleep_s > 0:
        time.sleep(sleep_s)


def _find_tap(
    nodes: list[dict[str, Any]],
    pattern: str,
    min_y: int = 0,
    max_y: int = 3000,
) -> tuple[int, int] | None:
    """Find the first node matching regex pattern within Y bounds."""
    rx = re.compile(pattern, re.IGNORECASE)
    for node in nodes:
        label = _node_label(node)
        if not label or not rx.search(label):
            continue
        pt = _parse_center(node.get("center"))
        if pt and min_y <= pt[1] <= max_y:
            return pt
    return None


def _encode_adb_text(text: str) -> str:
    """Encode query string for adb shell input text."""
    return text.strip().replace(" ", "%s")


def _open_warehouse_tab(serial: str) -> list[dict[str, Any]]:
    """Unlock emulator, open Costco app, dismiss passkey modal if shown, open Warehouse tab."""
    _run(["adb", "-s", serial, "shell", "wm", "dismiss-keyguard"])
    _run([
        "adb", "-s", serial, "shell", "monkey",
        "-p", COSTCO_PKG, "-c", "android.intent.category.LAUNCHER", "1",
    ])
    time.sleep(4)

    for _ in range(5):
        nodes = _walk(_layout(serial))
        # Close any open top overlay modal (Warehouses picker or prior Search Warehouse Inventory)
        close_pt = _find_tap(nodes, r"^close$", min_y=50, max_y=250)
        if close_pt:
            _tap(serial, *close_pt, sleep_s=1.5)
            continue
        # Dismiss passkey prompt if shown
        skip_pt = _find_tap(nodes, r"Skip for now")
        if skip_pt:
            _tap(serial, *skip_pt, sleep_s=1.5)
            continue
        # Already on Warehouse Tools screen?
        if _find_tap(nodes, r"Search Warehouse Inventory", min_y=450, max_y=900):
            return nodes
        # Tap bottom Warehouse tab
        wh_pt = _find_tap(nodes, r"^Warehouse$", min_y=2100, max_y=2380)
        if wh_pt:
            _tap(serial, *wh_pt, sleep_s=2.5)
            return _walk(_layout(serial))
        time.sleep(2)
    return _walk(_layout(serial))


def _switch_warehouse_if_needed(
    serial: str,
    nodes: list[dict[str, Any]],
    target_warehouse: str,
) -> list[dict[str, Any]]:
    """Switch active Costco warehouse if current warehouse differs from target."""
    # Check exact match on active warehouse title (avoids 'San Marcos' matching 'San Marcos Bus Ctr')
    target_norm = target_warehouse.strip().lower()
    for node in nodes:
        txt = str(node.get("text") or "").strip().lower()
        pt = _parse_center(node.get("center"))
        if pt and 200 <= pt[1] <= 420 and txt == target_norm:
            return nodes

    change_pt = _find_tap(nodes, r"Change my Warehouse", min_y=150, max_y=400)
    if not change_pt:
        return nodes
    _tap(serial, *change_pt, sleep_s=2.0)

    # Restrict picker search to foreground modal (stop before background 'My Warehouse')
    def fg_only(raw_nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for n in raw_nodes:
            if _node_label(n) == "My Warehouse" and (_parse_center(n.get("center")) or (0, 0))[1] < 350:
                break
            out.append(n)
        return out

    # If target warehouse is already listed in the nearby picker, tap it directly
    picker_nodes = fg_only(_walk(_layout(serial)))
    direct_pt: tuple[int, int] | None = None
    for node in picker_nodes:
        txt = str(node.get("text") or "").strip().lower()
        pt = _parse_center(node.get("center"))
        if pt and 400 <= pt[1] <= 2050 and txt == target_norm:
            direct_pt = pt
            break
    if direct_pt:
        _tap(serial, *direct_pt, sleep_s=1.0)
        confirm_pt = _find_tap(picker_nodes, r"Set as My Warehouse|Select Warehouse", min_y=2000, max_y=2350)
        if confirm_pt:
            _tap(serial, *confirm_pt, sleep_s=3.5)
        return _walk(_layout(serial))

    # Otherwise clear & enter target city/state in Warehouses picker
    clear_pt = _find_tap(picker_nodes, r"Clear text|Clear Search", min_y=200, max_y=400)
    if clear_pt:
        _tap(serial, *clear_pt, sleep_s=0.6)
    input_pt = _find_tap(picker_nodes, r"City/State or Zip Code", min_y=200, max_y=400) or (400, 307)
    _tap(serial, *input_pt, sleep_s=0.6)

    search_term = WAREHOUSE_ZIPS.get(
        target_warehouse.lower(),
        f"{target_warehouse}, CA" if "," not in target_warehouse else target_warehouse,
    )
    _run(["adb", "-s", serial, "shell", "input", "text", _encode_adb_text(search_term)])
    time.sleep(2.5)

    # Pick first autocomplete suggestion
    sug_nodes = fg_only(_walk(_layout(serial)))
    sug_pt = _find_tap(sug_nodes, r"California|CA", min_y=400, max_y=780)
    if sug_pt:
        _tap(serial, *sug_pt, sleep_s=2.5)

    # Select exact matching warehouse row (match text == target_warehouse first)
    list_nodes = fg_only(_walk(_layout(serial)))
    row_pt: tuple[int, int] | None = None
    for node in list_nodes:
        txt = str(node.get("text") or "").strip().lower()
        pt = _parse_center(node.get("center"))
        if pt and 400 <= pt[1] <= 2050 and txt == target_norm:
            row_pt = pt
            break
    if not row_pt:
        row_pt = _find_tap(list_nodes, rf"^{re.escape(target_warehouse)}\b", min_y=400, max_y=2050)
    if row_pt:
        _tap(serial, *row_pt, sleep_s=1.0)
    confirm_pt = _find_tap(list_nodes, r"Set as My Warehouse|Select Warehouse", min_y=2000, max_y=2350)
    if confirm_pt:
        _tap(serial, *confirm_pt, sleep_s=3.5)
    return _walk(_layout(serial))


def _extract_results(
    nodes: list[dict[str, Any]],
    warehouse: str,
    query: str,
) -> tuple[str | None, list[WarehouseItem], bool]:
    """Extract active warehouse banner, structured product cards, and no-match flag."""
    banner: str | None = None
    no_match = False

    # Stop reading once we hit the background Warehouse Tools screen nodes
    foreground_nodes: list[dict[str, Any]] = []
    for node in nodes:
        lbl = _node_label(node)
        if lbl == "My Warehouse" or lbl.startswith("Change my Warehouse"):
            break
        foreground_nodes.append(node)

    # Collect sequential TextView tokens below the header (y >= 580)
    tokens: list[tuple[str, str]] = []
    for node in foreground_nodes:
        txt = str(node.get("text") or "").replace("\n", " ").strip()
        desc = str(node.get("content-desc") or "").replace("\n", " ").strip()
        combined = f"{txt} {desc}"
        if "Showing results for" in txt:
            banner = txt
            continue
        if "No Match Found" in combined or "not able to find any matching products" in combined:
            no_match = True
            continue
        if node.get("class") != "android.widget.TextView" or not txt:
            continue
        pt = _parse_center(node.get("center"))
        if not pt or pt[1] < 580:
            continue
        tokens.append((txt, desc))

    item_num_rx = re.compile(r"^Item\s+(\d+)$", re.IGNORECASE)
    price_rx = re.compile(r"^\$\d[\d,]*(?:\.\d{2})?$")
    promo_rx = re.compile(r"^(After\s+\$[\d.,]+\s+OFF|\$[\d.,]+\s+OFF)", re.IGNORECASE)
    stock_rx = re.compile(r"^(In Stock|Low Stock|Out of Stock)$", re.IGNORECASE)

    # Group tokens into product cards anchored by 'Item <digits>'
    items: list[WarehouseItem] = []
    i = 0
    while i < len(tokens):
        txt, desc = tokens[i]
        m_item = item_num_rx.match(txt)
        if m_item and i > 0:
            name = tokens[i - 1][0]
            item_number = m_item.group(1)
            price: str | None = None
            promo: str | None = None
            stock: str | None = None
            j = i + 1
            while j < len(tokens):
                t_next, d_next = tokens[j]
                if j + 1 < len(tokens) and item_num_rx.match(tokens[j + 1][0]):
                    break
                if item_num_rx.match(t_next):
                    break
                if price is None and (price_rx.match(d_next) or price_rx.match(t_next)):
                    # Prefer content-desc because Costco formats '$83.97' in desc vs '$8397' in text
                    price = d_next if price_rx.match(d_next) else t_next
                elif promo is None and promo_rx.match(t_next):
                    promo = t_next
                elif stock is None and stock_rx.match(t_next):
                    stock = t_next
                j += 1
            items.append(
                WarehouseItem(
                    warehouse=warehouse,
                    query=query,
                    name=name,
                    item_number=item_number,
                    price=price,
                    promo=promo,
                    stock_status=stock,
                )
            )
            i = j
        else:
            i += 1
    return banner, items, no_match


def search_warehouse_inventory(
    serial: str,
    warehouse: str,
    query: str,
) -> dict[str, Any]:
    """Run one Warehouse Inventory search and return structured results."""
    nodes = _open_warehouse_tab(serial)
    nodes = _switch_warehouse_if_needed(serial, nodes, warehouse)

    # Open the Search Warehouse Inventory modal (retry once if UI was still settling)
    for _ in range(2):
        search_pt = _find_tap(nodes, r"Search Warehouse Inventory", min_y=450, max_y=900)
        if not search_pt:
            time.sleep(2.0)
            nodes = _walk(_layout(serial))
            continue
        _tap(serial, *search_pt, sleep_s=1.5)
        modal_nodes = _walk(_layout(serial))
        if _find_tap(modal_nodes, r"Search Warehouse Inventory", min_y=50, max_y=360):
            break
        nodes = modal_nodes

    _run(["adb", "-s", serial, "shell", "input", "text", _encode_adb_text(query)])
    time.sleep(0.8)
    _run(["adb", "-s", serial, "shell", "input", "keyevent", "66"])
    time.sleep(3.5)

    res_nodes = _walk(_layout(serial))
    banner, items, no_match = _extract_results(res_nodes, warehouse, query)
    # Retry Enter once if Gboard stayed open without submitting
    if not banner and not no_match and not items:
        _run(["adb", "-s", serial, "shell", "input", "keyevent", "66"])
        time.sleep(3.0)
        res_nodes = _walk(_layout(serial))
        banner, items, no_match = _extract_results(res_nodes, warehouse, query)

    fallback_lines: list[str] = []
    if not items and not no_match:
        for node in res_nodes:
            lbl = _node_label(node)
            pt = _parse_center(node.get("center"))
            if lbl and pt and pt[1] >= 480 and len(lbl) < 220 and lbl not in fallback_lines:
                fallback_lines.append(lbl)

    return {
        "warehouse": warehouse,
        "query": query,
        "banner": banner,
        "no_match": no_match,
        "count": len(items),
        "items": [asdict(i) for i in items],
        "fallback_lines": fallback_lines[:20],
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser(description="Search Costco Warehouse Inventory via Android emulator.")
    parser.add_argument("--query", required=True, help="Product keyword or Costco item number")
    parser.add_argument("--warehouse", default="San Marcos", help="Warehouse name (e.g. 'San Marcos', 'Vista', 'San Marcos Bus Ctr')")
    parser.add_argument("--avd", default=DEFAULT_AVD, help="Android AVD name (default: medium_phone)")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format")
    parser.add_argument("--stop-emulator", action="store_true", help="Stop emulator when done")
    args = parser.parse_args(argv)

    serial, _ = _ensure_emulator(args.avd)
    try:
        result = search_warehouse_inventory(serial, args.warehouse, args.query)
    finally:
        if args.stop_emulator:
            _run(["adb", "-s", serial, "emu", "kill"])

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(f"**Costco Warehouse Inventory — {result['warehouse']} (`{result['query']}`)**")
        if result["banner"]:
            print(result["banner"])
            if result["warehouse"].lower() not in result["banner"].lower():
                print(
                    f"[WARNING] Requested '{result['warehouse']}' but app banner reported: {result['banner']}"
                )
        if result["no_match"]:
            print("0 matches in warehouse inventory.")
        elif result["items"]:
            for idx, item in enumerate(result["items"], 1):
                price = item["price"] or "price n/a"
                promo = f" ({item['promo']})" if item["promo"] else ""
                status = item["stock_status"] or "status n/a"
                item_no = f"Item #{item['item_number']}" if item["item_number"] else ""
                print(f"{idx}. **{item['name']}** — **{price}**{promo} | {status} | {item_no}")
        else:
            print("No structured price cards parsed; visible lines:")
            for line in result["fallback_lines"]:
                print(f"- {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
