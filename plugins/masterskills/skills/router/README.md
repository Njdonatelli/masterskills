# router skill

Routes a task to the cheapest model and effort that can do it well, then dispatches it to a subagent on that model.

- `SKILL.md`: the skill (tiers, rules, procedure, coherence check, escalation)
- `router.py`: deterministic first-pass classifier. `python router.py "<task>" [--opus-failures N]` gives `{"model", "effort", "reason"}`
- `tests.json`: routing test table. `python router.py --test tests.json` runs it.

Verified on Claude Code 2.1.309. The skill loads from `~/.claude/skills/router/` and appears in the session's skill list. Dispatch uses the Agent tool `model` (haiku/sonnet/opus/fable) and `effort` parameters. The CLI flags `--model`, `--effort` and `--agents` are also confirmed present.

## Routing tests (18 cases, 4 passes)

| # | Prompt | Expected | Result |
|---|---|---|---|
| 1 | Fix the typo in README.md | haiku / low | pass |
| 2 | Reformat src/utils.py with black | haiku / low | pass |
| 3 | Summarize the errors in the build log | haiku / low | pass |
| 4 | Fix this syntax error in test_parser.py: missing colon on line 12 | haiku / low | pass |
| 5 | Update the docstring for the auth token refresh function | haiku / low | pass |
| 6 | Implement a /users/:id endpoint that returns profile data | sonnet / medium | pass |
| 7 | Review my PR diff for the checkout form component | sonnet / medium | pass |
| 8 | Debug why test_cart_total is failing with a KeyError traceback | sonnet / high | pass |
| 9 | Refactor the date helper into a separate module | sonnet / medium | pass |
| 10 | Design the architecture for a multi-tenant event ingestion service | opus / high | pass |
| 11 | Refactor the logging layer across the codebase, touching 12 files, and cut latency | opus / high | pass |
| 12 | Add a migration that drops the legacy orders column in production (risky) | opus / high | pass |
| 13 | Research and compare three state management options for our React app | opus / high | pass |
| 14 | Make it better (ambiguous) | opus / high | pass |
| 15 | Update the auth middleware to rotate secrets (risky) | opus / high | pass |
| 16 | Add a comment explaining the payments retry loop (risky word, doc-only) | haiku / low | pass |
| 17 | Investigate an intermittent race condition that corrupts the cache; root cause unknown | fable / max | pass |
| 18 | Implement retry backoff in the sync worker, after 2 Opus coherence failures | fable / max | pass |

Iteration log:

- **Pass 1, 13/16.** Fixed three misroutes. The log regex was too narrow (#3). The safety floor fired on a doc-only edit (#5). "profile data" was read as performance profiling (#6).
- **Pass 2, 15/16.** #5 was still floored because the code noun "function" blocked the doc-only exemption. Bare code nouns are now allowed.
- **Pass 3, 16/16.**
- **Pass 4, 18/18.** Added #15 and #16 from adversarial probes. A safety request with no task verb now reports the safety reason instead of "unclear".

## End-to-end dispatch

| Task | Route | Dispatched as | Coherence check | Outcome |
|---|---|---|---|---|
| Fix missing colon in `test_parser.py` | haiku / low | Agent `model: haiku, effort: low` | 4/4 | Re-ran `python test_parser.py`: 2 tests OK. Only line 7 changed. `parser.py` untouched. ~22 s. |
| Extract duplicated tax and money formatting from `cart.py`, `invoice.py`, `receipt.py` into `money.py` | opus / max (3 files) | Agent `model: opus, effort: max` | 4/4 | Re-ran `python test_shop.py`: 3 tests OK. Grep shows no inline tax or cents logic left. Opus found and disclosed a real issue: the originals used two different float formulas, so `invoice_line` now rounds half-cent ties one cent lower (`1.875`: `$2.03` became `$2.02`, reproduced). A cheaper tier would likely have missed this. |

Escalation (`--opus-failures 2`, which routes to Fable) was tested at the classifier level only (#18). No live Opus failure occurred to trigger it.
