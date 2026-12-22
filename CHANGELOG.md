# Changelog

## 1.0.0 — 2026-12-22

Initial public release by Sinbo Precision.

- `SKILL.md` — 12-point quick screen, 4-step review workflow, BLOCKER / WARNING / NOTE
  output format.
- `references/dfm-rules.md` — 18-rule sheet metal DFM rule book (SM-01 … SM-18) with
  formulas: bend radius, flange, hole-to-bend, relief, laser hole limits, tolerances,
  flat pattern (bend allowance / bend deduction / K-factor), finish, cost.
- `references/materials-and-finishes.md` — sheet alloys, bend radius factors, thickness
  tables, finishes and tolerance defaults.
- `references/rfq-checklist.md` — RFQ checklist and cost drivers.
- `scripts/sinbo_sheetmetal_dfm.py` — zero-dependency calculators: `min-radius`,
  `flange`, `hole-bend`, `relief`, `flat`, `hole`, `checklist`, `list`, with `--json`.
- `tests/test_sinbo_sheetmetal_dfm.py` — unit tests.
- `examples/` — sample review report and prompt examples (EN / 中文).
- `.claude-plugin/plugin.json` — Claude Code plugin manifest.
- MIT license.

> AI生成
