---
name: antigravity-docs-fetcher
description: "Keeps a local, searchable copy of the Antigravity docs. Search it for a feature or concept, fetch one page fresh, or refresh the whole copy about once a month."
---

# Antigravity Docs Fetcher

> **TLDR;ELI5:** Like keeping a printed manual on your desk instead of searching online every time, and swapping in a new printing each month.

## Overview
This skill manages a local repository of the Antigravity documentation, allowing you to search for specific articles or concepts quickly. It also provides the ability to update the repository by scraping the documentation index and fetching the latest articles.

## Dependencies
None.

## Quick Start
To search for a concept in the local documentation repository:
```bash
uv run ~/.gemini/config/skills/antigravity-docs-fetcher/scripts/antigravity_docs.py search --query "agents" --limit 5 --output search_results.json
```

## Utility Scripts

The `antigravity_docs.py` script provides the following subcommands:

### `search`
Search the local documentation repository for a specific keyword or phrase.
```bash
uv run ~/.gemini/config/skills/antigravity-docs-fetcher/scripts/antigravity_docs.py search --query "search_term" --limit 10 --output results.json
```

### `update`
Scrape the Antigravity documentation index, fetch articles, chunk them, and update the local repository. You should run this if the repository hasn't been updated in over a month.
```bash
uv run ~/.gemini/config/skills/antigravity-docs-fetcher/scripts/antigravity_docs.py update --limit 50 --output update_status.json
```

### `fetch`
Fetch a specific documentation article URL directly, parse it, and return its chunks. This is useful if a search result points to a URL but you want to re-fetch the latest version or a specific page not in the index.
```bash
uv run ~/.gemini/config/skills/antigravity-docs-fetcher/scripts/antigravity_docs.py fetch --url "https://antigravity.google/docs/agents" --output article.json
```

## Rate Limiting
The `update` and `fetch` commands enforce a strict rate limit of 1 request per second when fetching articles from `antigravity.google`.

## Error Handling & Common Mistakes
- **Empty Search Results:** If `search` returns no results, try using a broader or alternative query. The search uses simple case-insensitive substring matching on the chunks.
- **Missing Repository:** If `search` fails because the repository file doesn't exist, run the `update` command first to build the initial index.
- **JSON Output:** Always use the `--output` flag and parse the resulting JSON file instead of relying on standard output, as documentation chunks can be large.
