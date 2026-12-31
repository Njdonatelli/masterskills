# roast (skill)

The skill package for `/roast` (v2.0.0). See [SKILL.md](SKILL.md) for the full workflow.

## Layout

```
roast/
├── SKILL.md                          # 2-stage grounded panel workflow + tool integration + rules
├── scripts/
│   ├── brief_builder.py              # normalize inputs into one shared brief (--mode commercial|internal)
│   ├── verdict_synthesizer.py        # epistemic weights, 4 veto gates, KILL rules, centered lift/drag
│   ├── cheapest_test_designer.py     # riskiest assumption -> falsifiable test (--mode commercial|internal)
│   └── test_roast_scripts.py         # stdlib unittest + pytest suite (incl. 100k-grid monotonicity)
├── references/
│   ├── adversarial_panel_canon.md    # why five hostile, grounded lenses beat one polite reviewer
│   ├── verdict_synthesis_method.md   # weighting, 4 veto gates, KILL overrides, trimmed confidence
│   └── cheapest_test_canon.md        # commercial & internal validation experiments before building
└── assets/
    ├── roast_brief_worksheet.md      # fillable brief worksheet
    └── example_roast_verdict.md      # a full worked roast
```

## Tools (all stdlib, `--help` + `--sample`, no LLM calls)

```bash
python scripts/brief_builder.py --sample
python scripts/verdict_synthesizer.py --sample
python scripts/cheapest_test_designer.py --sample
python -m unittest discover -s scripts -v
```

## Design notes

- **The verdict is reproducible, not vibes.** `verdict_synthesizer.py` uses epistemically rebalanced default weights (`Investigator 0.30 / Critic 0.25 / Analyst 0.20 / Customer 0.15 / Champion 0.10`, with `--customer-grounded` opt-in for `0.30` Customer weight when backed by real buyer data), four non-compensatory veto gates, severe-gate KILL rules, centered lift/drag (`w_i * (s_i - 5.5)`), and core-seat trimmed confidence.
- **Commercial and internal modes.** Both `brief_builder.py` and `cheapest_test_designer.py` support `--mode commercial|internal` so non-monetized tools, skills, and workflows get real falsifiable tests without SaaS friction.
