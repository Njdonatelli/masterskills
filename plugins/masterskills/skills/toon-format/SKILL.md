---
name: toon-format
description: "Encode/decode TOON for compact LLM data"
---

# TOON Format (Token-Oriented Object Notation, Spec v4.4)

> **TLDR;ELI5:** A compact, CSV-meets-YAML wrapper for JSON that skips repeated field names so LLMs read uniform tables in ~40-60% fewer tokens while catching dropped rows.

Official repo: `https://github.com/toon-format/toon` | Spec v4.4 (2026-10-08): `https://github.com/toon-format/spec` | File extension: `.toon` | Media type: `text/toon` (UTF-8, LF endings).

## 1. When to Use vs. Skip

| Data shape / workflow | Use | Why |
| --- | --- | --- |
| Uniform arrays of objects (rows, logs, DB/API records) sent **into** an LLM prompt | **TOON** | ~35-60% fewer tokens than pretty JSON; `[N]` length and `{fields}` header catch truncation and missing fields. |
| Uniform keyed maps (config, feature flags, records by ID) | **TOON** (keyed tabular) | Declares fields once; ~55% fewer tokens than JSON. |
| Uniform objects with uniform nested sub-objects (e.g. `temp: {min, max}`) | **TOON** (nested field group) | Folds nested keys into the header while rows stay flat. |
| Deeply nested or irregular/non-uniform JSON | **Minified JSON** | TOON loses its tabular win (+1.6% larger on mixed/nested benchmark track). |
| Strictly flat 2D table where structural validation is unneeded | **CSV / TSV** | CSV is ~6% smaller than TOON for pure flat data. |
| Multi-turn tool-call **outputs** on smaller/open-weight models | **JSON** | *Notation Matters* (arXiv:2605.29676) found TOON causes parse cascades and ~9pp drops on open-weight agentic tool loops. |
| Latency-bound local or quantized models | **Measure first** | Compact JSON can run faster despite more tokens on some local setups. |

## 2. Core Syntax (Spec v4.4)

Four structural forms (chosen automatically from data shape):

- **Inline form (§9.1):** Primitive array on the header line.
  ```toon
  alerts[2]: frost,wind
  ```
- **Tabular form (§9.3):** Uniform object array; optional nested field group (`temp{min,max}`) folds uniform sub-objects into the header.
  ```toon
  forecast[3]{day,temp{min,max},condition,rainChance}:
    Mon,-2,4,snow,80
    Tue,1,7,cloudy,20
    Wed,3,11,sunny,5
  ```
- **Keyed tabular form (§9.5):** Object whose values share one uniform shape (`[N:]`); each row carries its own key.
  ```toon
  environments[2:]{region,replicas,debug}:
    production: eu-central-1,6,false
    staging: eu-central-1,2,true
  ```
- **List form (§9.2, §9.4):** Fallback for mixed types or non-uniform objects; one `- ` item per element (bare `-` for an empty object).

Formatting rules:
- **Delimiters:** Comma `,` (default), tab `\t` (fewest tokens), or pipe `|`. Scoped per array.
- **Indentation & line endings:** 2-space indent; encoders emit LF (`\n`), decoders accept CRLF.
- **Quoting:** Strings are quoted only when required (e.g., contains active delimiter, colon, leading/trailing space, or mimics bool/null/number).
- **Comments:** Full-line `#` comments are stripped on decode and never emitted on encode.

## 3. CLI & SDK Usage

Install globally (`@toon-format/cli`) or run on demand with `npx --yes @toon-format/cli`:

```powershell
# Encode JSON -> TOON (auto-detected by extension)
toon input.json -o output.toon

# Decode TOON -> JSON (auto-detected by extension)
toon data.toon -o output.json

# Pipe from stdin and measure token savings
Get-Content data.json -Raw | toon --stats
Get-Content data.toon -Raw | toon --decode

# Use tab delimiter for extra token savings (PowerShell)
toon input.json --delimiter "`t" -o output.toon
# Bash equivalent:
# toon input.json --delimiter $'\t' -o output.toon
```

TypeScript SDK (`@toon-format/toon`):

```ts
import { encode, decode, encodeLines } from '@toon-format/toon'

const toon = encode(data)        // JSON value -> TOON string
const json = decode(toon)        // TOON string -> JSON value
for (const line of encodeLines(largeData)) process.stdout.write(`${line}\n`)
```

MCP proxy for converting JSON tool responses to TOON: `Tooner` (`https://github.com/chaindead/tooner`).

## 4. LLM Prompting Rules

- **Show, do not explain:** One brief tabular example beats a paragraph describing the spec.
- **Fence inputs:** Wrap TOON payloads in ```` ```toon ```` code blocks.
- **Template outputs:** When requesting TOON output, show the exact expected header template (including `[N]` if known and `{fields}`).
- **Separate reasoning from formatting:** Let reasoning run free-form first, then serialize to TOON at the output boundary (*Let Me Speak Freely*, arXiv:2408.02442: strict syntax mid-reasoning hurts accuracy 10-15%).
- **Validate on ingest:** Check row count against `[N]` and field count against `{fields}` when consuming untrusted or LLM-generated TOON.
