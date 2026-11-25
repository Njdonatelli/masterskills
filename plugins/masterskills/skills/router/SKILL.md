---
name: router
description: Route a task to the cheapest Claude model and effort that can do it well (Haiku / Sonnet / Opus / Fable; low / medium / high / max), then dispatch it to a subagent on that model. Use when the user says "/router", "route this", "which model should do this", "use the cheapest model", or asks to dispatch work by model tier. Also use to escalate a task after a dispatched result fails its coherence check.
---

# Router: model and effort selection

Pick the cheapest model that can do the task well. Return the choice before any work starts. Then dispatch the work to a subagent on that model.

The router does not do the work itself. It classifies, dispatches, and checks the result.

## Tiers

| Model | Use for | Default effort |
|---|---|---|
| **haiku** | Doc and comment edits, typos, formatting, boilerplate, simple file ops (rename/move), log reading, single-file syntax fixes | low |
| **sonnet** | Feature work, endpoints/API code, code review, single-area refactors, debugging, security scanning, writing tests | medium (high for debugging) |
| **opus** | Architecture, system design, multi-file (3+) refactors, migrations, performance work, research and option comparison, critical/production bugs. Also every unclear or safety-sensitive task | high (medium for light review/summary) |
| **fable** | Only two cases: (1) difficult investigations — intermittent, nondeterministic, race/deadlock/memory corruption, root cause unknown, reverse-engineering; (2) escalation after Opus fails the coherence check twice on the same task | max |

Effort `max` costs the most tokens and time, so it is the default only for the Fable tier. On Haiku, Sonnet and Opus, use it only where a measured quality gain justifies it.

Rules that override the table:

- **Unclear → Opus.** No task-type signal, or you cannot say what "done" is.
- **Safety floor → Opus.** Production, migrations, data deletion, auth, secrets, credentials, payments, billing, PII, permissions, force-push. Exception: doc/comment-only edits that do not change behavior stay on Haiku.
- **File count.** 2 files → at least Sonnet. 3+ files → Opus.
- **Fable is never a default.** A single buzzword ("investigate") is not enough. It needs a hard-investigation signal plus investigation framing, or the escalation rule.

## Procedure

1. **Classify.** Run the deterministic first pass:
   ```bash
   python ~/.claude/skills/router/router.py "<task text>"
   ```
   It returns `{"model", "effort", "reason"}`. Add `--opus-failures N` when escalating.
2. **Sanity-check.** Read the task and any files it names. Override the script only with a stated reason (for example, the "small fix" touches 6 files). Never route below the safety floor.
3. **Announce.** Before any work, output one line:
   `Route: <model> / <effort> — <reason>`
4. **Dispatch.** Call the Agent tool with `model: "<model>"` and `effort: "<effort>"` (the user's request to use this router is the explicit effort request the Agent tool requires). Give the subagent a complete brief: goal, files, constraints, and what "done" means. Tell it to run its own verification and report the command and output.
   - Outside a session with the Agent tool, the same choice works from the CLI:
     `claude --model <model> --effort <effort> -p "<brief>"`, or define a named agent with `claude --agents '{"<name>": {"model": "<model>", "description": "...", "prompt": "..."}}'`.
5. **Coherence check** the result (below). Pass → report the result. Fail → escalate.

## Coherence check

A dispatched result passes only if all four hold. Check them yourself; do not trust the subagent's summary.

1. **Verification reproduces.** The result names a command it ran (test, build, script). Re-run it here. It must pass.
2. **Claims match changes.** Every file it says it changed is changed (diff or Read). No unexplained changes elsewhere.
3. **Requirements covered.** Each explicit requirement in the task maps to a change or an answer.
4. **No contradictions.** The explanation agrees with the code and output (for example, it does not say "tests pass" when they fail).

## Escalation

- Haiku or Sonnet fails once → re-dispatch one tier up, same effort or higher, with the failure details in the brief.
- Opus fails once → re-dispatch Opus once at `max` effort with the failed checks in the brief.
- Opus fails twice on the same task → run `router.py "<task>" --opus-failures 2` (returns Fable / max) and dispatch to Fable with both failure reports.
- Fable fails → stop. Report both attempts to the user; do not loop.

## Examples

- "Fix this syntax error in test_parser.py" → `haiku / low` — single-file syntax fix.
- "Implement a /users/:id endpoint" → `sonnet / medium` — feature/API work.
- "Debug why test_cart_total fails with KeyError" → `sonnet / high` — debugging.
- "Refactor logging across 12 files and cut latency" → `opus / high` — multi-file + performance.
- "Add a migration dropping a column in production" → `opus / high` — safety floor.
- "Make it better" → `opus / high` — unclear.
- "Investigate an intermittent race condition; root cause unknown" → `fable / max` — hard investigation.

## Maintenance

Test table: `python ~/.claude/skills/router/router.py --test ~/.claude/skills/router/tests.json`. When the router misroutes, add the case to `tests.json` with the right answer, fix the signals in `router.py`, and re-run until all cases pass.
