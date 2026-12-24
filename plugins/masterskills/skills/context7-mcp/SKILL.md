---
name: context7-mcp
description: "Look up live library docs via Context7"
---

> **TLDR;ELI5:** Checks the latest official manual for a coding library before writing code, instead of guessing from older memory.

When the user asks about libraries, frameworks, or needs code examples, use Context7 to fetch current documentation instead of relying on training data.

## When to Use This Skill

### When to Invoke Automatically

Invoke Context7 MCP proactively without waiting to be asked when:

- **Fast-moving frameworks and SDKs**: Writing, configuring, or debugging code that uses rapidly evolving libraries (such as Next.js, React, Tailwind CSS, Vercel AI SDK, Supabase, or Stripe) where breaking changes or deprecated APIs are common.
- **Pinned or recent versions**: `package.json`, `requirements.txt`, `Cargo.toml`, or another dependency file specifies a recent or specific major version of a library.
- **New or niche packages**: Working with newly released or less common packages to prevent hallucinating function signatures, flags, or configuration options.
- **Setup, scaffolding, and migrations**: Initializing project scaffolding, configuring authentication or ORMs, or migrating between major library versions.
- **Direct library requests**: The user asks setup or configuration questions ("How do I configure a Next.js proxy?"), requests library code ("Write a Prisma query for..."), asks for API references ("What are the Supabase auth methods?"), needs an exact fact from library source (a default value, a signature, or where an error comes from), or mentions specific frameworks (React, Vue, Svelte, Express, Tailwind, etc.).

### When to Skip

Do not invoke Context7 MCP for:

- **Core language and standard library logic**: Pure JavaScript, Python, SQL, regex, or algorithmic logic that does not depend on external packages.
- **Internal codebase logic**: Questions or edits strictly involving local files, custom architecture, or internal business logic without external SDK calls.
- **Stable, basic syntax**: Simple HTML/CSS or long-unchanged standard features where fetching external documentation adds unnecessary latency and token overhead.

## How to Fetch Documentation

### Step 1: Resolve the Library ID

Call `resolve-library-id` with:

- `libraryName`: The library name extracted from the user's question
- `query`: What to look up in the library's documentation (improves relevance ranking)

### Step 2: Select the Best Match

From the resolution results, choose based on:

- Exact or closest name match to what the user asked for
- Higher benchmark scores indicate better documentation quality
- If the user mentioned a version (e.g., "React 19"), prefer version-specific IDs

### Step 3: Fetch the Documentation

Call `query-docs` with:

- `libraryId`: The selected Context7 library ID (e.g., `/vercel/next.js`)
- `query`: What to look up in the library's documentation, scoped to a single concept

If the user's question spans multiple distinct concepts (e.g. routing and auth and caching), make a separate `query-docs` call per concept with the same library ID, unless the question is about how the concepts interact — combined queries dilute ranking and return shallow results for each topic.

### Step 4: Read the Source When Docs Are Not Exact

If the `query-code` tool is available, use it for exact facts the docs may not state: a signature or type, a default value, an option name, where an error message comes from, or how something works inside.

- `libraryId`: an ID that `resolve-library-id` marks with "Source code", usually the GitHub repository (e.g. `/colinhacks/zod`). `/websites/...` and `/llmstxt/...` IDs have no source
- Start with `grep` (`fixed_strings: true` for error messages) or `definition` for a symbol, then `read` the file range the result gives. `references`, `outline` and `list` also exist
- Follow the result's "Next:" line for the read, page or count call to make next. Most questions need 1 to 4 calls; stop at 6
- `version` takes a git tag, e.g. `v3.24.2`. A tag that is not a docs version is indexed first ("being indexed"). If indexing fails, the answer lists the docs versions you can use
- If it answers "being indexed", call again every 30 seconds for up to 3 minutes (a first index usually takes 1 to 3), then answer from `query-docs`. These calls do not count toward the 6
- Cite the file and line of the source you used

### Step 5: Use the Documentation

Incorporate the fetched documentation into your response:

- Answer the user's question using current, accurate information
- Include relevant code examples from the docs
- Cite the library version when relevant

## Guidelines

- **Be specific**: Describe what to look up in the library's documentation, but keep each query to a single concept
- **One topic per query**: Split multi-topic questions into separate `query-docs` calls — resolve the library ID once, then query per concept, unless the question is about how the concepts interact
- **Version awareness**: When users mention versions ("Next.js 16", "React 19"), use version-specific library IDs if available from the resolution step
- **Prefer official sources**: When multiple matches exist, prefer official/primary packages over community forks
