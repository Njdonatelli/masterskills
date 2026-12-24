---
name: job-search
description: "Sweep ATS boards and screen job postings"
---

# Job Search Discovery & Screening

> **TLDR;ELI5:** Like a recruiter who checks every listing in full and only hands you jobs you actually qualify for.

Repeatable pipeline for finding, parsing, and screening live W-2 roles that match Nick's verified profile. Single sources of truth for constraints and facts remain `C:\Users\nicol\.gemini\context\job_search.md`, `C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\AGENTS.md`, and `C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\resumes\CANONICAL_FACTS.json`.

## 1. Check Active Pipeline & Recent Screen-Outs

Before searching, check `C:\Users\nicol\GitHub\daily-log\GOALS.md` and the latest vault memory files under `C:\Users\nicol\Documents\Second Brain\Agentic OS\Memories\` so already-applied employers and recently screened-out URLs are skipped. `job_sweep.py` automatically parses `GOALS.md` to skip submitted companies unless `--no-auto-skip` is passed.

## 2. Sweep Verified Live ATS Boards & Local Portals

Run `job_sweep.py` against [ats_boards.json](references/ats_boards.json) (Greenhouse, Ashby, Lever, SmartRecruiters, Workday) with safe concurrency to avoid Greenhouse throttling:

```powershell
python C:\Users\nicol\.gemini\config\skills\job-search\scripts\job_sweep.py --source all --track all --mode all --limit 40 --format md
```

- **Filters:** `--source all|greenhouse|ashby|lever|smartrecruiters|workday`, `--track all|gis|it_support|data|ops_automation|compliance`, `--mode all|remote|local`, `--workers 8`, `--deep`, `--out path.json`, `--format md|json`, `--skip-companies a,b`.
- **Maintain the registry:** Add newly discovered live boards with `--add-board greenhouse <slug>` (or `ashby`, `lever`, `smartrecruiters`) and check for stale slugs with `--prune-dead` (dry-run by default; pass `--apply` to save).

Scan San Diego municipal and local portals via the workspace parser (GovernmentJobs requires `firecrawl-local` on `http://localhost:3002`, because direct HTTP requests time out):

```powershell
python C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\scraper\parse_jobs.py scan-portals --group all --parse-matches --workers 2 --out C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\scraper\parsed\portal_scan.json
```

## 3. Run Targeted Boolean Web Queries

For employers outside the JSON board registry (water districts, North County private employers, higher education, tribal employers, Workday/ADP/BambooHR/iCIMS, staffing agencies), run the proven Boolean templates in [query_playbook.md](references/query_playbook.md) via `search_web`.

- **ZipRecruiter links:** Never retry or bypass Cloudflare checks. Follow the 5-route lookup order in [query_playbook.md](references/query_playbook.md) and `C:\Users\nicol\Documents\Second Brain\02 Projects\Job Search and Income\ZipRecruiter Listing Method.md` to locate the primary employer ATS copy.

## 4. Parse Every Full Posting Before Recommending

Pass every shortlisted candidate URL through `parse_jobs.py` (Tier 1 native ATS APIs/PDFs, Tier 2 `firecrawl-local`, Tier 3 Edge headless) and read the full requirements text:

```powershell
python C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\scraper\parse_jobs.py parse "<url1>" "<url2>" --out C:\Users\nicol\Projects\Outreach-Sales-Proposals-and-LinkedIn\scraper\parsed\batch.json
```

Never recommend a role from a search snippet, job-board summary, or scraper mirror.

## 5. Apply Hard Qualification Screen

Recommend a role only when every stated requirement is confirmed against `job_search.md` and `CANONICAL_FACTS.json`:

- **Level:** Exclude `Senior`, `Sr.`, `Staff`, `Principal`, `Lead`, `Manager`, `Director`, `VP`, `Chief`, `Architect`, and Level `III`/`IV`/`V` titles.
- **Experience:** Require `<= 2.5 years` (reject hard `3+ years` minimums unless explicitly transferable or preferred-only).
- **Geography & Schedule:** Onsite or hybrid strictly inside San Diego County plus Temecula, Murrieta, and San Clemente (~1 hour rush-hour max). Outside that radius must be 100% remote and open to California applicants (reject EMEA/APAC/non-CA hub traps). Reject shifts starting earlier than **5:00 AM PT** (`8:00 AM ET`).
- **Pay flexibility:** Sub-`$30/hr` roles are eligible if the title/experience advances Nick's resume toward higher-paying roles.
- **Domain blockers:** Reject active Secret/TS/polygraph clearance requirements (Public Trust is allowed), required satellite/SAR/multispectral/thermal remote sensing (Nick's imagery classification is aerial/LiDAR only), required non-English bilingual fluency, and **dangerous or high-hazard physical roles** (e.g., tree cutter/arborist/climbing, high-voltage linework, roofing, demolition, hazmat handling).
- **Native-preference roles:** Include only after every other criterion passes.

## 6. Output Format

Deliver two clearly separated sections:

- **Verified Matches:** Ranked shortlist with title, employer, work mode and location, stated pay, 1-line fit and caveat check, and direct ATS URL.
- **UNVERIFIED:** Every CAPTCHA-blocked, login-walled, or unreadable posting with its URL and blocking reason (never silently dropped).

Stop after presenting the shortlist; build resumes (`verify_resume.py --strict`) and pre-fill applications only for roles Nick selects, and never submit an application.
