# Sinbo Sheet Metal DFM Skill

> Agent Skill · Sheet metal design-for-manufacturability review (laser cut + press brake)
> **Maintained by [Sinbo Precision](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing folded sheet metal parts —
laser-cut blanks, press-brake bends, inserts and finishes — before the drawing goes to
the shop.

It gives the agent a **12-point quick screen**, an **18-rule DFM rule book** (SM-01 …
SM-18), **material / finish / thickness tables**, and a **zero-dependency calculator**
for minimum bend radius, flange length, hole-to-bend distance, bend relief, flat pattern
(bend allowance + bend deduction) and laser hole limits.

## What it covers

| Area | What the skill knows |
|---|---|
| Bends | minimum inside radius by alloy (6061-T6 needs 2×T, 5052 only 0.5×T) · flange length · bend relief · bend count & direction |
| Holes | hole-to-bend distance · minimum laser hole / slot · edge distance · sharp cutout corners |
| Flat pattern | bend allowance · bend deduction · K-factor · 90° and arbitrary angles · grain direction |
| Tolerances | laser ±0.1 mm · bend ±0.3 mm / ±0.5° · ISO 2768-m |
| Materials | CRS/SPCC, galvanized, 304/316 stainless, 5052/6061/3003 aluminium, brass, copper, titanium |
| Joining | tapped threads on thin sheet · PEM inserts / weld nuts · welding notes |
| Finish | powder coat, anodize, zinc plating, bead blast — build thickness & masking |
| Cost | cost drivers and the cheapest ways to reduce a quote |

## What's in the box

```
sinbo-sheet-metal-dfm-skill/
├── SKILL.md                       # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md               # SM-01 … SM-18 rule book + formulas
│   ├── materials-and-finishes.md  # alloys, bend-radius factors, thickness, finishes
│   └── rfq-checklist.md           # what to send for a quote + cost drivers
├── scripts/
│   └── sinbo_sheetmetal_dfm.py    # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_sheetmetal_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                        # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone it into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_sheetmetal_dfm.py min-radius --thickness 2 --material al6061
# al6061 · T 2 mm → min inside radius R4 (2×T) → suggested standard R4
# WARNING: 6061-T6 cracks at tight bends — use R ≥ 2×T, 5052-H32, or annealed material

python3 scripts/sinbo_sheetmetal_dfm.py hole-bend --thickness 2 --radius 2 --distance 8 --hole-dia 5
# hole Ø5 centre 8 mm from bend line → TOO CLOSE (need ≥ 9.5 mm centre / ≥ 7 mm edge)

python3 scripts/sinbo_sheetmetal_dfm.py flat --a 60 --b 40 --thickness 2 --radius 2 --angle 90
# bend allowance 4.4 mm · bend deduction 3.6 mm · flat length 96.4 mm
```

Commands: `min-radius` · `flange` · `hole-bend` · `relief` · `flat` · `hole` ·
`checklist` · `list`. Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this sheet metal bracket: 6061-T6 aluminium, 2.0 mm thick, laser cut + press
> brake, inside bend R2, hole Ø5 8 mm from a bend line, flange 8 mm, M4 tapped hole in
> the sheet."

The agent runs the calculator and answers with a `BLOCKER / WARNING / NOTE` table citing
rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision) is a CNC machining and manufacturing
supplier in Dongguan, China offering laser cutting, sheet metal fabrication, stamping,
CNC machining, casting, injection molding and finishing. This skill packages the
everyday sheet-metal DFM checks used when quoting and programming folded parts.

> **Note:** numbers are general shop defaults for laser cut + air bending. Confirm
> critical parts with your supplier. This is a design review aid, not a formal
> inspection report or certified drawing.

## Attribution & license

Original content © 2026 Sinbo Precision, licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
