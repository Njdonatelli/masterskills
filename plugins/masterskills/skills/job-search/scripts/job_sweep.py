#!/usr/bin/env python3
"""Deterministic multi-ATS job sweeper for Nick's target role tracks.

Sweeps verified live boards in references/ats_boards.json (Greenhouse, Ashby,
Lever, SmartRecruiters, Workday), auto-skips employers already logged in
GOALS.md, enforces Nick's title/geography/experience/clearance filters, and
outputs a ranked shortlist for full-posting verification via scraper/parse_jobs.py.

Stdlib only. Never bypasses CAPTCHAs or anti-scrape gates.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import html
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.error
import urllib.request

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_BOARDS_FILE = SKILL_DIR / "references" / "ats_boards.json"
DEFAULT_GOALS_FILE = Path(r"C:\Users\nicol\GitHub\daily-log\GOALS.md")
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

TRACK_PATTERNS: dict[str, re.Pattern[str]] = {
    "gis": re.compile(
        r"\b(gis|geographic\s+information|geospatial|cartograph|mapping|spatial|arcgis|qgis)\b",
        re.IGNORECASE,
    ),
    "it_support": re.compile(
        r"\b(it\s+support|help\s*desk|service\s+desk|desktop\s+support|technical\s+support|"
        r"tech\s+support|application\s+support|product\s+support|support\s+analyst|"
        r"support\s+specialist|support\s+technician|systems\s+support|it\s+technician|"
        r"it\s+specialist|systems\s+specialist|support\s+engineer|customer\s+support|"
        r"member\s+support|client\s+support|it\s+administrator|systems\s+administrator|"
        r"computer\s+support|network\s+support|soc\s+support|information\s+technology)\b",
        re.IGNORECASE,
    ),
    "data": re.compile(
        r"\b(data\s+analyst|junior\s+data|associate\s+data|business\s+analyst|"
        r"data\s+operations|data\s+specialist|data\s+coordinator|database)\b",
        re.IGNORECASE,
    ),
    "ops_automation": re.compile(
        r"\b(operations\s+analyst|operations\s+specialist|operations\s+coordinator|"
        r"operations\s+associate|business\s+operations|revenue\s+operations|revops|"
        r"sales\s+operations|marketing\s+operations|people\s+operations|talent\s+operations|"
        r"technical\s+operations|platform\s+operations|customer\s+operations|field\s+operations|"
        r"workflow|automation|crm|implementation\s+specialist|onboarding\s+specialist|"
        r"solutions\s+specialist|project\s+coordinator)\b",
        re.IGNORECASE,
    ),
    "compliance": re.compile(
        r"\b(compliance\s+specialist|compliance\s+analyst|trust\s*(?:&|and)\s*safety|"
        r"508\s+compliance|quality\s+assurance\s+analyst)\b",
        re.IGNORECASE,
    ),
}

TITLE_EXCLUDE_RE = re.compile(
    r"\b("
    r"senior|sr\.?|staff|principal|lead|manager|director|head\s+of|vp|vice\s+president|"
    r"chief|architect|iii|iv|v\b|level\s+3|tier\s+3|l3|intern\b|internship|fellow|"
    r"supervisor|account\s+executive|sales\s+rep|bdr|sdr|recruiter|counsel|attorney|lawyer|"
    r"physician|nurse|therapist|clinical|pharmacist|scientist|machine\s+learning|"
    r"software\s+engineer|backend|frontend|full.?stack|devops|sre|infrastructure\s+engineer|"
    r"security\s+engineer|product\s+manager|designer|payroll|tax|accounting|controller|"
    r"treasury|underwriting|actuar|legal|police|firefighter|lifeguard|recreation|"
    r"custodian|driver|mechanic|electrician|plumber|carpenter|janitor|cook|chef|cashier|"
    r"warehouse|forklift|dental|veterinary|night\s+shift|"
    r"arborist|tree\s+(?:cutter|trimmer|climber|worker)|lineman|lineworker|linework|"
    r"roofer|roofing|demolition|hazmat|hazardous\s+materials|logger|logging|"
    r"emea|apac|europe|\buk\b|london|dublin|berlin|paris|munich|amsterdam|toronto|vancouver|"
    r"india|bengaluru|singapore|sydney|melbourne|tokyo|brazil|mexico|latam|poland|spain|"
    r"germany|france|ireland|australia|canada|philippines|manila|argentina|colombia|ukraine|"
    r"east\s+coast|\best\b|"
    r"bilingual|spanish|french|german|japanese|portuguese|mandarin|korean|italian|chinese"
    r")\b",
    re.IGNORECASE,
)

LOCAL_GEO_RE = re.compile(
    r"\b(san\s+diego|oceanside|carlsbad|vista|san\s+marcos|escondido|encinitas|"
    r"solana\s+beach|del\s+mar|temecula|murrieta|san\s+clemente|poway|la\s+jolla|"
    r"la\s+mesa|chula\s+vista|el\s+cajon|santee|national\s+city|coronado|pauma)\b",
    re.IGNORECASE,
)

REMOTE_INTL_OR_HYBRID_RE = re.compile(
    r"\b(emea|apac|europe|uk|united\s+kingdom|london|dublin|ireland|germany|berlin|munich|"
    r"france|paris|spain|netherlands|amsterdam|poland|india|bengaluru|bangalore|singapore|"
    r"australia|sydney|melbourne|japan|tokyo|brazil|mexico|latam|argentina|colombia|"
    r"philippines|manila|israel|ontario|quebec|toronto|vancouver|montreal|calgary|ottawa|"
    r"canada|costa\s+rica|south\s+africa|au|phl|ukraine|honduras|romania|serbia|czech|"
    r"portugal|italy|sweden|norway|finland|denmark|belgium|switzerland|east\s+coast|est|edt|"
    r"hybrid|in-office|on-site|onsite)\b",
    re.IGNORECASE,
)

NON_CA_HUB_RE = re.compile(
    r"\b(new\s+york|ny|nyc|texas|tx|austin|boston|ma|chicago|il|seattle|wa|denver|co|"
    r"atlanta|ga|florida|fl|virginia|va|dc|san\s+francisco|bay\s+area|los\s+angeles|"
    r"dallas|houston|miami|phoenix|salt\s+lake|utah|michigan|ohio|minnesota|"
    r"north\s+carolina|pennsylvania|maryland|oregon|arizona|washington|colorado|"
    r"massachusetts)\b",
    re.IGNORECASE,
)

US_OR_CA_RE = re.compile(
    r"\b(united\s+states|us|u\.s\.|usa|california|ca|nationwide|all\s+states|pacific)\b",
    re.IGNORECASE,
)

PAY_RE = re.compile(
    r"(?:"
    r"\$\s?\d{2,3},\d{3}(?:\.\d{2})?(?:\s*[-–—to]+\s*\$?\s?\d{2,3},\d{3}(?:\.\d{2})?)?(?:\s*(?:/|per\s+)?(?:yr|year|annually))?"
    r"|\$\s?\d{2,3}\s?[kK](?:\s*[-–—to]+\s*\$?\s?\d{2,3}\s?[kK])?"
    r"|\$\s?\d{2,3}(?:\.\d{2})?(?:\s*[-–—to]+\s*\$?\s?\d{2,3}(?:\.\d{2})?)?\s*(?:/|per\s+)(?:hr|hour)"
    r")",
    re.IGNORECASE,
)
HARD_YEARS_RE = re.compile(
    r"(?:minimum|at\s+least|require[ds]?|must\s+have|bring)\s+(?:of\s+)?(\d{1,2})\+?\s*years?",
    re.IGNORECASE,
)
ANY_YEARS_RE = re.compile(r"\b(\d{1,2})\s*\+?\s*(?:[-–]\s*\d{1,2}\s*)?years?\b", re.IGNORECASE)
HARD_BLOCKER_RE = re.compile(
    r"(?:active\s+(?:top\s+)?secret|ts/sci|polygraph|"
    r"must\s+(?:live|reside)\s+in\s+(?:new\s+york|texas|austin|nyc|boston|chicago|seattle|denver|atlanta|san\s+francisco)|"
    r"(?:3|4|5)\s*days?\s*(?:a|per)\s*week\s*in\s*(?:our\s*)?(?:sf|san\s+francisco|nyc|new\s+york|austin|boston|chicago|seattle|denver|atlanta|la|los\s+angeles)|"
    r"excluding\s+[^.\n]{0,60}\b(?:california|ca|pacific)\b|"
    r"(?:not\s+(?:eligible|available|hiring|open)\s+in|(?:cannot|unable\s+to)\s+hire\s+in)[^.\n]{0,80}\b(?:california|ca)\b|"
    r"(?:select\s+locations\s*\(|restricted\s+to|only\s+in|must\s+(?:be\s+located|live|reside)\s+in)\s*(?:the\s+)?"
    r"(?:central,\s*mountain\s*(?:,|or|and)\s*eastern|eastern\s*(?:,|or|and)\s*central|eastern\s+time(?:\s+zone)?\s+only)|"
    r"(?:required|must\s+have)[^.\n]{0,60}\b(?:sar|multispectral|thermal\s+imagery|satellite\s+imagery)\b)",
    re.IGNORECASE,
)
EARLY_SHIFT_RE = re.compile(
    r"\b(\d{1,2})(?::(\d{2}))?\s*a\.?m\.?"
    r"(?:\s*(?:[-–—]|to)\s*\d{1,2}(?::\d{2})?\s*p\.?m\.?)?"
    r"\s*(p[sd]?t|pacific|m[sd]?t|mountain|c[sd]?t|central|e[sd]?t|eastern)\b",
    re.IGNORECASE,
)
_TZ_TO_PT_OFFSET = {"p": 0, "m": -1, "c": -2, "e": -3}


def has_early_shift(text: str) -> bool:
    """Return True if text specifies a shift starting earlier than 5:00 AM PT (8:00 AM ET)."""
    for hr_s, _min_s, tz in EARLY_SHIFT_RE.findall(text):
        hr = int(hr_s)
        if not 1 <= hr <= 12:
            continue
        hr24 = 0 if hr == 12 else hr
        pt_hr = hr24 + _TZ_TO_PT_OFFSET[tz[0].lower()]
        if pt_hr < 5:
            return True
    return False

WORKDAY_SEARCH_TERMS = ("GIS", "IT Support", "Help Desk", "Data Analyst", "Operations")


def fetch_json(
    url: str,
    *,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
    timeout: int = 10,
    retries: int = 2,
) -> tuple[int, Any]:
    """Fetch JSON with 429/5xx backoff to prevent Greenhouse/ATS throttling."""
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"

    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, json.loads(raw)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return 404, None
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(1.2 * (attempt + 1))
                continue
            return exc.code, None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
            if attempt < retries:
                time.sleep(0.8 * (attempt + 1))
                continue
            return 0, None
    return 0, None


def strip_html(raw: str) -> str:
    """Strip HTML tags and normalize whitespace."""
    txt = html.unescape(raw or "")
    txt = re.sub(r"<[^>]+>", " ", txt)
    return re.sub(r"\s+", " ", txt).strip()


def match_tracks(title: str, allowed_tracks: set[str]) -> list[str]:
    """Return matching canonical role tracks for a title, excluding senior/non-target titles."""
    if not title or TITLE_EXCLUDE_RE.search(title):
        return []
    matched: list[str] = []
    for name, pat in TRACK_PATTERNS.items():
        if name in allowed_tracks and pat.search(title):
            matched.append(name)
    return matched


def check_location(location: str, *, mode: str = "all", is_remote: bool = False, workplace_type: str = "") -> str | None:
    """Classify location as 'local', 'remote', or None (rejected) under Nick's geo rules."""
    loc = (location or "").strip()
    wt = (workplace_type or "").strip().lower()
    is_local = bool(LOCAL_GEO_RE.search(loc))

    if is_local:
        return "local" if mode in ("all", "local") else None

    if wt in ("onsite", "on-site", "hybrid"):
        return None

    remote_signal = is_remote or wt == "remote" or bool(re.search(r"\bremote\b", loc, re.IGNORECASE))
    if not remote_signal:
        return None
    if mode not in ("all", "remote"):
        return None
    if REMOTE_INTL_OR_HYBRID_RE.search(loc):
        return None
    if NON_CA_HUB_RE.search(loc) and not US_OR_CA_RE.search(loc):
        return None
    return "remote"


def quick_screen_body(body_text: str) -> dict[str, Any]:
    """Extract pay, years mentions, and hard blockers from full job description text."""
    hard_years = [int(y) for y in HARD_YEARS_RE.findall(body_text) if int(y) <= 15]
    all_years = sorted({int(y) for y in ANY_YEARS_RE.findall(body_text) if int(y) <= 15})[:6]
    pays = list(dict.fromkeys(PAY_RE.findall(body_text)))[:3]
    hard_block = (
        bool(HARD_BLOCKER_RE.search(body_text))
        or has_early_shift(body_text)
        or any(y >= 3 for y in hard_years)
    )
    return {"pays": pays, "years": all_years, "hard_block": hard_block}


def extract_applied_companies(goals_path: Path) -> set[str]:
    """Parse already-applied company/board tokens from GOALS.md Applied lines."""
    if not goals_path.is_file():
        return set()
    skip: set[str] = set()
    text = goals_path.read_text(encoding="utf-8", errors="ignore")
    for line in text.splitlines():
        if not re.search(r"^\s*-\s+Applied\s+", line):
            continue
        # Capture parenthesized employer names, e.g. "(Linear Product Support...)"
        m = re.search(r"\(([^,;)]+)", line)
        if m:
            first_word = re.sub(r"[^a-z0-9]", "", m.group(1).strip().split()[0].lower())
            if len(first_word) >= 3:
                skip.add(first_word)
            # Also catch compound names like "iSpot", "GitLab", "Bitfocus", "Helix Water"
            joined2 = re.sub(r"[^a-z0-9]", "", "".join(m.group(1).strip().split()[:2]).lower())
            if len(joined2) >= 4:
                skip.add(joined2)
    return skip


def scan_greenhouse(
    slug: str,
    allowed_tracks: set[str],
    mode: str,
    deep: bool,
) -> list[dict[str, Any]]:
    """Sweep one Greenhouse public board."""
    suffix = "?content=true" if deep else ""
    status, data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs{suffix}")
    if status != 200 or not isinstance(data, dict) or not isinstance(data.get("jobs"), list):
        return []
    hits: list[dict[str, Any]] = []
    for job in data["jobs"]:
        title = str(job.get("title") or "")
        tracks = match_tracks(title, allowed_tracks)
        if not tracks:
            continue
        loc = str((job.get("location") or {}).get("name") or "")
        geo = check_location(loc, mode=mode)
        if geo is None:
            continue
        pays: list[str] = []
        years: list[int] = []
        if deep:
            sc = quick_screen_body(strip_html(str(job.get("content") or "")))
            if sc["hard_block"]:
                continue
            pays = sc["pays"]
            years = sc["years"]
        hits.append(
            {
                "ats": "greenhouse",
                "board": slug,
                "id": str(job.get("id") or ""),
                "title": title,
                "tracks": tracks,
                "geo": geo,
                "location": loc,
                "updated": str(job.get("updated_at") or "")[:10],
                "pays": pays,
                "years": years,
                "url": str(job.get("absolute_url") or f"https://job-boards.greenhouse.io/{slug}/jobs/{job.get('id')}"),
            }
        )
    return hits


def scan_ashby(slug: str, allowed_tracks: set[str], mode: str) -> list[dict[str, Any]]:
    """Sweep one Ashby public board (includes compensation and workplaceType)."""
    status, data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
    if status != 200 or not isinstance(data, dict) or not isinstance(data.get("jobs"), list):
        return []
    hits: list[dict[str, Any]] = []
    for job in data["jobs"]:
        title = str(job.get("title") or "")
        tracks = match_tracks(title, allowed_tracks)
        if not tracks:
            continue
        loc = str(job.get("location") or "")
        wt = str(job.get("workplaceType") or "")
        geo = check_location(loc, mode=mode, is_remote=bool(job.get("isRemote")), workplace_type=wt)
        if geo is None:
            continue
        body = strip_html(str(job.get("descriptionHtml") or job.get("descriptionPlain") or ""))
        sc = quick_screen_body(body)
        if sc["hard_block"]:
            continue
        comp_summary = str((job.get("compensation") or {}).get("compensationTierSummary") or "")
        pays = [comp_summary] if comp_summary else sc["pays"]
        hits.append(
            {
                "ats": "ashby",
                "board": slug,
                "id": str(job.get("id") or ""),
                "title": title,
                "tracks": tracks,
                "geo": geo,
                "location": f"{loc} ({wt})" if wt else loc,
                "updated": str(job.get("publishedAt") or "")[:10],
                "pays": pays,
                "years": sc["years"],
                "url": str(job.get("jobUrl") or f"https://jobs.ashbyhq.com/{slug}/{job.get('id')}"),
            }
        )
    return hits


def scan_lever(slug: str, allowed_tracks: set[str], mode: str) -> list[dict[str, Any]]:
    """Sweep one Lever public board."""
    status, data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    if status != 200 or not isinstance(data, list):
        return []
    hits: list[dict[str, Any]] = []
    for job in data:
        title = str(job.get("text") or "")
        tracks = match_tracks(title, allowed_tracks)
        if not tracks:
            continue
        cats = job.get("categories") or {}
        loc = str(cats.get("location") or "")
        wt = str(job.get("workplaceType") or "")
        geo = check_location(loc, mode=mode, workplace_type=wt)
        if geo is None:
            continue
        body = strip_html(str(job.get("descriptionPlain") or job.get("description") or ""))
        sc = quick_screen_body(body)
        if sc["hard_block"]:
            continue
        created_ms = job.get("createdAt")
        updated = ""
        if isinstance(created_ms, (int, float)) and created_ms > 0:
            updated = time.strftime("%Y-%m-%d", time.gmtime(created_ms / 1000.0))
        hits.append(
            {
                "ats": "lever",
                "board": slug,
                "id": str(job.get("id") or ""),
                "title": title,
                "tracks": tracks,
                "geo": geo,
                "location": f"{loc} ({wt})" if wt else loc,
                "updated": updated,
                "pays": sc["pays"],
                "years": sc["years"],
                "url": str(job.get("hostedUrl") or f"https://jobs.lever.co/{slug}/{job.get('id')}"),
            }
        )
    return hits


def scan_smartrecruiters(slug: str, allowed_tracks: set[str], mode: str) -> list[dict[str, Any]]:
    """Sweep one SmartRecruiters public company board."""
    status, data = fetch_json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=100")
    if status != 200 or not isinstance(data, dict) or not isinstance(data.get("content"), list):
        return []
    hits: list[dict[str, Any]] = []
    for job in data["content"]:
        title = str(job.get("name") or "")
        tracks = match_tracks(title, allowed_tracks)
        if not tracks:
            continue
        loc_obj = job.get("location") or {}
        country = str(loc_obj.get("country") or "").lower()
        is_rem = bool(loc_obj.get("remote"))
        if country not in ("us", "usa", "") and not is_rem:
            continue
        parts = [str(loc_obj.get(k) or "") for k in ("city", "region", "country")]
        loc = ", ".join(p for p in parts if p)
        if is_rem:
            loc = f"{loc} (Remote)".strip()
        geo = check_location(loc, mode=mode, is_remote=is_rem)
        if geo is None:
            continue
        pid = str(job.get("id") or "")
        hits.append(
            {
                "ats": "smartrecruiters",
                "board": slug,
                "id": pid,
                "title": title,
                "tracks": tracks,
                "geo": geo,
                "location": loc,
                "updated": str(job.get("releasedDate") or "")[:10],
                "pays": [],
                "years": [],
                "url": f"https://jobs.smartrecruiters.com/{slug}/{pid}",
            }
        )
    return hits


def scan_workday(target: dict[str, str], allowed_tracks: set[str], mode: str) -> list[dict[str, Any]]:
    """Sweep one verified Workday CXS JSON search endpoint."""
    hits_by_url: dict[str, dict[str, Any]] = {}
    for term in WORKDAY_SEARCH_TERMS:
        status, data = fetch_json(
            target["api_url"],
            method="POST",
            payload={"appliedFacets": {}, "limit": 20, "offset": 0, "searchText": term},
        )
        if status != 200 or not isinstance(data, dict):
            break
        for job in data.get("jobPostings", []):
            title = str(job.get("title") or "")
            ext = str(job.get("externalPath") or "")
            if not ext:
                continue
            tracks = match_tracks(title, allowed_tracks)
            if not tracks:
                continue
            loc = str(job.get("locationsText") or "")
            geo = check_location(loc, mode=mode)
            if geo is None:
                continue
            full_url = target["base_url"].rstrip("/") + ext
            hits_by_url[full_url] = {
                "ats": "workday",
                "board": target["id"],
                "id": ext.rsplit("_", 1)[-1],
                "title": title,
                "tracks": tracks,
                "geo": geo,
                "location": loc,
                "updated": str(job.get("postedOn") or ""),
                "pays": [],
                "years": [],
                "url": full_url,
            }
    return list(hits_by_url.values())


def probe_board_alive(ats: str, slug: str) -> bool:
    """Verify whether an ATS board slug currently returns active postings."""
    if ats == "greenhouse":
        st, d = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
        return st == 200 and isinstance(d, dict) and bool(d.get("jobs"))
    if ats == "ashby":
        st, d = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
        return st == 200 and isinstance(d, dict) and bool(d.get("jobs"))
    if ats == "lever":
        st, d = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
        return st == 200 and isinstance(d, list) and bool(d)
    if ats == "smartrecruiters":
        st, d = fetch_json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=1")
        return st == 200 and isinstance(d, dict) and int(d.get("totalFound", 0)) > 0
    return False


def render_markdown(hits: list[dict[str, Any]], limit: int, stats: dict[str, Any]) -> str:
    """Format hits as a scannable markdown shortlist."""
    lines = [
        f"# ATS Job Sweep ({stats['total_hits']} matched across {stats['boards_scanned']} boards in {stats['elapsed_s']:.1f}s)",
        f"- Sources: {', '.join(stats['sources'])} | Tracks: {', '.join(stats['tracks'])} | Mode: {stats['mode']}",
        f"- Auto-skipped companies: {stats['skipped_count']}",
        "",
    ]
    if not hits:
        lines.append("No matching open roles found for the current filters.")
        return "\n".join(lines)

    for idx, h in enumerate(hits[:limit], 1):
        pay_str = ", ".join(h["pays"][:2]) if h["pays"] else "Pay unlisted"
        yr_str = f" | yrs={h['years']}" if h["years"] else ""
        tracks_str = "/".join(h["tracks"])
        lines.append(
            f"**{idx} → {h['board']} — {h['title']}** "
            f"[{h['ats']} · {tracks_str} · {h['geo']}]"
        )
        lines.append(f"  {h['location']} | {pay_str} | {h['updated'] or 'date n/a'}{yr_str}")
        lines.append(f"  {h['url']}")
        lines.append("")
    lines.append("Next step: verify shortlisted URLs with `scraper\\parse_jobs.py parse <urls...>` before recommending.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Multi-ATS job sweeper for Nick's target tracks.")
    parser.add_argument("--boards-file", type=Path, default=DEFAULT_BOARDS_FILE)
    parser.add_argument("--goals-file", type=Path, default=DEFAULT_GOALS_FILE)
    parser.add_argument("--source", default="all", help="Comma-separated: all, greenhouse, ashby, lever, smartrecruiters, workday")
    parser.add_argument("--track", default="all", help="Comma-separated: all, gis, it_support, data, ops_automation, compliance")
    parser.add_argument("--mode", choices=("all", "remote", "local"), default="all")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent workers (keep <=8 for Greenhouse rate limits)")
    parser.add_argument("--deep", action="store_true", help="Fetch full Greenhouse descriptions to pre-screen pay/years/blockers")
    parser.add_argument("--skip-companies", default="", help="Comma-separated extra board slugs to skip")
    parser.add_argument("--no-auto-skip", action="store_true", help="Do not auto-skip companies found in GOALS.md")
    parser.add_argument("--limit", type=int, default=40)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--out", type=Path, help="Optional JSON output file")
    parser.add_argument("--add-board", nargs=2, metavar=("ATS", "SLUG"), help="Verify and add a board slug to ats_boards.json")
    parser.add_argument("--prune-dead", action="store_true", help="Check ats_boards.json for dead boards (dry-run unless --apply)")
    parser.add_argument("--apply", action="store_true", help="Apply --prune-dead changes to ats_boards.json")
    args = parser.parse_args(argv)

    registry: dict[str, Any] = json.loads(args.boards_file.read_text(encoding="utf-8"))

    if args.add_board:
        ats, slug = args.add_board[0].lower(), args.add_board[1].strip()
        if ats not in ("greenhouse", "ashby", "lever", "smartrecruiters"):
            print(f"Unsupported ATS '{ats}'. Use greenhouse, ashby, lever, or smartrecruiters.", file=sys.stderr)
            return 2
        if not probe_board_alive(ats, slug):
            print(f"REJECTED: {ats}/{slug} returned no active postings.", file=sys.stderr)
            return 1
        existing = set(registry.get(ats, []))
        if slug not in existing:
            registry[ats] = sorted(existing | {slug}, key=str.lower)
            args.boards_file.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
            print(f"ADDED live board: {ats}/{slug} (total {ats}: {len(registry[ats])})")
        else:
            print(f"ALREADY PRESENT: {ats}/{slug}")
        return 0

    if args.prune_dead:
        dead: dict[str, list[str]] = {}
        for ats in ("greenhouse", "ashby", "lever", "smartrecruiters"):
            slugs = list(registry.get(ats, []))
            with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 8))) as pool:
                results = list(pool.map(lambda s: (s, probe_board_alive(ats, s)), slugs))
            dead[ats] = [s for s, ok in results if not ok]
            print(f"[{ats}] alive={len(slugs) - len(dead[ats])}/{len(slugs)} dead={len(dead[ats])}")
        if args.apply:
            for ats, rm in dead.items():
                rm_set = set(rm)
                registry[ats] = [s for s in registry.get(ats, []) if s not in rm_set]
            args.boards_file.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
            print(f"Applied prune to {args.boards_file}")
        else:
            print("Dry-run only. Pass --prune-dead --apply to remove dead slugs.")
        return 0

    all_sources = ["greenhouse", "ashby", "lever", "smartrecruiters", "workday"]
    sources = all_sources if args.source == "all" else [s.strip().lower() for s in args.source.split(",") if s.strip()]
    all_tracks = list(TRACK_PATTERNS.keys())
    tracks = all_tracks if args.track == "all" else [t.strip().lower() for t in args.track.split(",") if t.strip()]
    allowed_tracks = set(tracks)

    skip = set() if args.no_auto_skip else extract_applied_companies(args.goals_file)
    for extra in args.skip_companies.split(","):
        cleaned = re.sub(r"[^a-z0-9]", "", extra.strip().lower())
        if cleaned:
            skip.add(cleaned)

    def should_skip(slug: str) -> bool:
        norm = re.sub(r"[^a-z0-9]", "", slug.lower())
        return norm in skip

    t0 = time.time()
    tasks: list[tuple[str, Any]] = []
    if "greenhouse" in sources:
        for s in registry.get("greenhouse", []):
            if not should_skip(s):
                tasks.append(("greenhouse", s))
    if "ashby" in sources:
        for s in registry.get("ashby", []):
            if not should_skip(s):
                tasks.append(("ashby", s))
    if "lever" in sources:
        for s in registry.get("lever", []):
            if not should_skip(s):
                tasks.append(("lever", s))
    if "smartrecruiters" in sources:
        for s in registry.get("smartrecruiters", []):
            if not should_skip(s):
                tasks.append(("smartrecruiters", s))
    if "workday" in sources:
        for wd in registry.get("workday", []):
            if not should_skip(wd.get("id", "")):
                tasks.append(("workday", wd))

    def run_task(item: tuple[str, Any]) -> list[dict[str, Any]]:
        kind, target = item
        if kind == "greenhouse":
            return scan_greenhouse(target, allowed_tracks, args.mode, args.deep)
        if kind == "ashby":
            return scan_ashby(target, allowed_tracks, args.mode)
        if kind == "lever":
            return scan_lever(target, allowed_tracks, args.mode)
        if kind == "smartrecruiters":
            return scan_smartrecruiters(target, allowed_tracks, args.mode)
        if kind == "workday":
            return scan_workday(target, allowed_tracks, args.mode)
        return []

    raw_hits: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = [pool.submit(run_task, t) for t in tasks]
        for fut in as_completed(futs):
            raw_hits.extend(fut.result())

    # Deduplicate by canonical URL and sort newest + local/pay-disclosed first
    seen_urls: set[str] = set()
    hits: list[dict[str, Any]] = []
    for h in raw_hits:
        if h["url"] not in seen_urls:
            seen_urls.add(h["url"])
            hits.append(h)

    hits.sort(
        key=lambda x: (
            x.get("geo") == "local",
            x.get("updated") or "",
            bool(x.get("pays")),
            x.get("board") or "",
        ),
        reverse=True,
    )

    stats = {
        "boards_scanned": len(tasks),
        "total_hits": len(hits),
        "elapsed_s": round(time.time() - t0, 2),
        "sources": sources,
        "tracks": tracks,
        "mode": args.mode,
        "skipped_count": len(skip),
    }

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"stats": stats, "hits": hits}, indent=2), encoding="utf-8")

    if args.format == "json":
        print(json.dumps({"stats": stats, "hits": hits[: args.limit]}, indent=2))
    else:
        print(render_markdown(hits, args.limit, stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
