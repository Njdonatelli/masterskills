# Job Search Query Playbook & Operational Gotchas

Consolidated from all conducted job searches across Antigravity and Claude Code sessions (Boolean `search_web` templates, regional employer targets, ZipRecruiter resolution routes, and ATS operational lessons).

---

## 1. Boolean `search_web` Templates by Track

Swap the current year when filtering for freshness (or omit the year token if results are sparse). Always verify returned URLs with `scraper\parse_jobs.py parse` before recommending.

### Track A: Remote US / Pacific / California — IT, Product & Application Support
```text
("Technical Support Specialist" OR "Product Support Specialist" OR "IT Support" OR "Help Desk" OR "Implementation Specialist" OR "Operations Specialist") ("Remote" OR "San Diego" OR "Carlsbad" OR "Oceanside" OR "San Marcos") (site:job-boards.greenhouse.io OR site:jobs.ashbyhq.com OR site:jobs.lever.co) -Senior -Lead -Manager -Staff
```
```text
("Technical Support" OR "Product Support" OR "Customer Support" OR "IT Support" OR "Help Desk" OR "Implementation Specialist") ("Remote") ("US" OR "United States" OR "Pacific" OR "California") (site:jobs.ashbyhq.com OR site:job-boards.greenhouse.io) -Senior -Lead -Manager -Director -Staff
```
```text
("Application Support" OR "IT Support Technician" OR "Help Desk Technician") "remote" "California" (site:job-boards.greenhouse.io OR site:jobs.lever.co OR site:jobs.ashbyhq.com OR site:applytojob.com)
```

### Track B: GIS & Geospatial (Local San Diego + Remote US)
```text
("GIS Technician" OR "GIS Analyst" OR "Geospatial Analyst") ("San Diego" OR "Oceanside" OR "Carlsbad" OR "San Marcos" OR "Escondido" OR "Vista" OR "Temecula" OR "Remote") (site:boards.greenhouse.io OR site:job-boards.greenhouse.io OR site:jobs.ashbyhq.com OR site:jobs.lever.co OR site:governmentjobs.com)
```
```text
("GIS Technician" OR "GIS Analyst" OR "GIS Specialist" OR "Geospatial") ("San Diego" OR "Encinitas" OR "Carlsbad" OR "Oceanside" OR "San Marcos" OR "Escondido" OR "Vista" OR "Temecula" OR "La Mesa" OR "Remote") "ArcGIS" -Senior -Lead -Manager -Director -III -IV
```
```text
("GIS Technician" OR "GIS Specialist" OR "Geospatial Analyst") "remote" "United States" (site:applytojob.com OR site:bamboohr.com OR site:workable.com OR site:smartrecruiters.com)
```

### Track C: Data Analyst, Operations & Automation (Entry / Associate / Junior)
```text
("GIS" OR "Geospatial" OR "Data Analyst" OR "Operations Specialist" OR "Operations Analyst" OR "Business Analyst") ("San Diego" OR "Oceanside" OR "Carlsbad" OR "San Marcos" OR "Escondido" OR "Vista" OR "Remote") ("0-2" OR "1-2" OR "1+ year" OR "2 years" OR "entry level" OR "Associate") (site:jobs.ashbyhq.com OR site:job-boards.greenhouse.io OR site:jobs.lever.co) -Senior -Lead -Manager
```
```text
site:jobs.ashbyhq.com ("Operations" OR "Automation" OR "Support" OR "Data Analyst") ("Remote" OR "San Diego") "California" -Senior -Lead -Staff -Manager
```
```text
("Operations Coordinator" OR "Data Analyst" OR "Automation" OR "CRM") ("remote" OR "San Diego" OR "Carlsbad" OR "Oceanside" OR "San Marcos" OR "Escondido") (site:job-boards.greenhouse.io OR site:jobs.lever.co OR site:jobs.ashbyhq.com) ("junior" OR "entry" OR "associate")
```

### Track D: North County San Diego Local Employers (Private, Water Districts, Higher Ed, Tribal)
```text
("IT Support" OR "Help Desk" OR "Desktop Support" OR "Technical Support" OR "Support Specialist") ("San Marcos" OR "Oceanside" OR "Carlsbad" OR "Vista" OR "Escondido" OR "Encinitas" OR "San Diego" OR "Temecula") (site:job-boards.greenhouse.io OR site:jobs.ashbyhq.com OR site:jobs.lever.co OR site:bamboohr.com OR site:governmentjobs.com) -Senior -Lead -Manager
```
```text
("GIS" OR "IT Support" OR "Help Desk" OR "Systems" OR "Data Analyst" OR "Technical Support") ("Vallecitos Water" OR "Vista Irrigation" OR "Olivenhain" OR "Palomar College" OR "MiraCosta" OR "NCTD" OR "San Diego County Water Authority" OR "Pala Band" OR "Rincon Band" OR "Pechanga" OR "Sycuan") ("Apply" OR "Careers") -Senior -Manager -Director
```
```text
("GIS Technician" OR "GIS Specialist" OR "GIS Analyst" OR "IT Support" OR "Help Desk" OR "Data Analyst") ("MiraCosta" OR "Palomar College" OR "UC San Diego" OR "UCSD" OR "Tri-City" OR "Palomar Health" OR "Viasat" OR "Illumina" OR "SDG&E")
```

### Track E: GovernmentJobs Regional Municipal Search
```text
site:governmentjobs.com ("San Diego" OR "Oceanside" OR "Carlsbad" OR "San Marcos" OR "Escondido" OR "Vista" OR "Encinitas" OR "Temecula" OR "Murrieta" OR "SANDAG") ("GIS" OR "IT Support" OR "Information Technology" OR "Help Desk" OR "Data Analyst")
```
Direct GovernmentJobs regional search URLs (scrape via `firecrawl-local`, never plain HTTP):
- `https://www.governmentjobs.com/jobs?keyword=GIS&location=San+Diego%2C+CA&distance=50&isTransfer=false&isPromotional=false`
- `https://www.governmentjobs.com/jobs?keyword=IT+Support&location=San+Diego%2C+CA&distance=50&isTransfer=false&isPromotional=false`
- `https://www.governmentjobs.com/jobs?keyword=Help+Desk&location=San+Diego%2C+CA&distance=50&isTransfer=false&isPromotional=false`
- `https://www.governmentjobs.com/jobs?keyword=Data+Analyst&location=San+Diego%2C+CA&distance=50&isTransfer=false&isPromotional=false`
- `https://www.governmentjobs.com/jobs?keyword=Information+Technology+Technician&location=San+Diego%2C+CA&distance=50&isTransfer=false&isPromotional=false`

Note: GovernmentJobs clean print bulletins live at `https://www.governmentjobs.com/careers/<agency>/jobs/newprint/<job_id>` and parse cleanly through `parse_jobs.py` (`firecrawl-local` / Edge).

---

## 2. ZipRecruiter 5-Route Resolution Method

ZipRecruiter links (`job-redirect?match_token=...` and `/c/<company>/Job/...`) sit behind Cloudflare security verification. Try the link at most once; never retry, spoof, or solve CAPTCHAs. Resolve through primary copies in order:

1. **Indeed & Dice:** Search both for the exact title and employer name.
2. **Exact-title web search:** `"<Exact Job Title>" <Company> -site:ziprecruiter.com` plus `<Company> careers`.
3. **Employer ATS direct:** Check JazzHR (`applytojob.com`), ClearCompany (`clearcompany.com`), Recooty (`careerspage.io`), Greenhouse, Ashby, Lever, Workday (`myworkdayjobs.com`), iCIMS, Paylocity, ADP (`workforcenow.adp.com`), GovernmentJobs, and USAJOBS.
4. **ATS-linking aggregators:** Check `remoterocketship.com` (follow its `"Posted on <company>'s careers page"` link and judge from the ATS page, never the aggregator blurb).
5. **Reputable job-board mirrors:** Built In, LinkedIn guest page, Glassdoor — confirm matching title, location/remote terms, and posting date.

**Trust guardrails:**
- Reject scraper/mirror sites (garbled boilerplate or off-domain Apply links); keep the role in **UNVERIFIED** if no primary copy exists.
- An older or different-location copy can only **screen out** a listing, never qualify one.
- A ZipRecruiter `"Remote"` tag frequently hides non-US or hybrid locations; verify location on the primary ATS. Pay listed only on ZipRecruiter remains unverified.

---

## 3. Target Local San Diego & North County Employer Watchlist

Beyond `scraper\portals.json` (12 GovJobs cities/SANDAG, Stantec, Lemoine, CSUSM), monitor these recurring regional employers:

- **Water & Transit Districts (GovJobs):** `sdcwa` (SD County Water Authority), `vallecitos` (Vallecitos Water), `olivenhain` (Olivenhain MWD), `vid` / `vidh2o` (Vista Irrigation), `helixwater` (Helix Water), `otaywater` (Otay Water), `padredam` (Padre Dam), `sweetwater` (Sweetwater Authority), `nctd` (North County Transit), `sdmts` (SD MTS), `portofsandiego` (Port of San Diego).
- **Local Environmental / GIS Consultancies:** Stantec (Solana Beach / San Diego, Oracle Cloud via `stantec.jobs`), Dudek (Encinitas, Greenhouse `dudek`), AECOM (SmartRecruiters `AECOM2`), SWCA, ICF, Tetra Tech, NV5, Kleinfelder, Geosyntec, HDR, WSP, Kimley-Horn, Michael Baker, Woolpert, Dewberry.
- **North County & San Diego Private / Healthcare / Higher Ed:** TERI Inc. (Oceanside, ADP), Viasat (Carlsbad), Illumina (San Diego, Workday), ResMed (SmartRecruiters `ResMed`), Platform Science (Greenhouse `platformscience`), RxSafe (Vista), The Elizabeth Hospice (Escondido), Vuori (Carlsbad), TaylorMade (Carlsbad), STR (Carlsbad/San Diego), Axos Bank (San Diego), MiraCosta College, Palomar College, CSU San Marcos (`careers.csusm.edu`), UC San Diego (`jobs.ucsd.edu`), San Diego Zoo Wildlife Alliance, Sempra / SDG&E.
- **Tribal Employers (Native-preference — qualify on all standard criteria first):** Pala Band of Mission Indians, Rincon Band of Luiseño Indians, Pechanga, Sycuan, Barona, Viejas.
- **Staffing Agencies (registered / tracked):** Actalent, Robert Half, Apex Systems, Randstad, Insight Global, TEKsystems, Aerotek.

---

## 4. Empirical ATS & Scraping Gotchas

- **Greenhouse throttling:** Probing `boards-api.greenhouse.io` with `>=20` concurrent threads across large lists triggers rate limiting and silently drops valid boards. Keep `--workers` at `8` with exponential retry on HTTP 429/5xx.
- **Ashby compensation & workplace:** Pass `?includeCompensation=true` to `api.ashbyhq.com/posting-api/job-board/<slug>` to capture `compensationTierSummary`, `isRemote`, and `workplaceType` (`Remote` / `Hybrid` / `OnSite`). Reject `OnSite` or `Hybrid` outside San Diego County even if `"Remote"` appears elsewhere in the text.
- **GovernmentJobs direct HTTP timeout:** Direct `urllib` requests to `governmentjobs.com` (including `/rss`) hang/timeout behind edge protection. Always route GovernmentJobs through `firecrawl-local` (`http://localhost:3002`) via `scraper\parse_jobs.py`.
- **Workday CXS endpoints:** Public `/wday/cxs/<tenant>/<site>/jobs` POST endpoints frequently change `<site>` slugs or return HTTP 401/422/429 (Illumina `illumina-careers` works live). For single-job parsing, `parse_jobs.py parse` extracts the exact `<site>` from any `myworkdayjobs.com/.../job/...` URL automatically.
- **Geo traps in "Remote" listings:** Always check both location string AND full body text for `"Remote - EMEA"`, `"Remote - Canada"`, `"3 days/week in SF/NYC/Austin"`, `"must reside in EST"`, or excluded US states (California is sometimes excluded from remote pay bands).
- **Title traps in ATS feeds:** `parse_jobs.py` flags `years_over_2` on any `3+` mention (including "preferred" or "3+ years in business"). Always read `requirements_excerpt` / `raw_content` before dismissing a `SCREEN_OUT` that might be a preferred-only qualification or a `REVIEW_QUALIFIED` that hides a mandatory tool/experience blocker (e.g., CSUSM Position Description PDFs must be downloaded and read, not just the listing page).
