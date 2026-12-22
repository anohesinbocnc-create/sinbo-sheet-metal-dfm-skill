---
name: sinbo-sheet-metal-dfm
description: >-
  Design and review sheet metal parts for manufacturability: minimum bend radius,
  flange length, hole-to-bend distance, bend relief, laser-cut hole and slot limits,
  K-factor flat patterns, bend tolerances, material thickness, welding, inserts and
  surface finish. Returns a BLOCKER / WARNING / NOTE review with concrete numbers.
  Use whenever the user asks to design, review, audit or quote a sheet metal, laser
  cut, press brake or folded part, or mentions sheet metal DFM, bend allowance,
  flat pattern or "can this be bent". 适用于钣金件、激光切割、折弯件的设计、审查与报价前检查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill
  category: sheet-metal-dfm
---

# Sinbo Precision — Sheet Metal DFM (laser cut + press brake)

Shop-floor DFM knowledge for folded sheet metal parts — laser-cut blanks, press-brake
bends, inserts and finishing — packaged as a reusable Agent Skill.

Goal: **first-time-right** — a part that bends without cracking, fits after welding,
and doesn't need a second setup you didn't budget for.

## When to use this skill

- "Can this sheet metal part be made?" / "这个钣金件好不好折？"
- Review a DXF / STEP / drawing of a bracket, cover, panel or chassis
- Check bend radius, flange length, hole-to-bend distance, bend relief
- Calculate bend allowance, bend deduction and the flat-pattern length
- Choose thickness, material, finish or tolerance for a laser-cut / bent part

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | SPCC / CRS mild steel (use 5052 for aluminium, 304 for stainless) |
| Thickness | 2.0 mm |
| Process | laser cut + press brake (air bend) |
| General tolerance | ISO 2768-m |
| Finish | as-cut / deburred |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Inside bend radius | ≥ 1×T (2×T for 6061-T6) | SM-01 |
| 2 | Flange length | ≥ 4×T + R | SM-02 |
| 3 | Hole edge to bend line | ≥ 2.5×T + R | SM-03 |
| 4 | Bend relief at inside corners | width ≥ T (min 1 mm), depth ≥ R + 1.5T | SM-04 |
| 5 | Hole / slot minimum size | hole Ø ≥ T (min 0.8 mm), slot width ≥ 1.5×T | SM-05 |
| 6 | Edge distance | hole centre ≥ 2×T from edge | SM-06 |
| 7 | Bend count / direction | keep bends ≤ 4 and same-direction groups | SM-07 |
| 8 | Tolerance class | laser ±0.1 mm, bend ±0.5° / ±0.3 mm | SM-08 |
| 9 | Sharp inside cutout corners | radius ≥ 0.5 mm | SM-09 |
| 10 | Tapped hole / insert on thin sheet | PEM insert or weld nut when T < 2×D | SM-10 |
| 11 | Flat pattern | use K-factor, check grain direction | SM-13 |
| 12 | Finish & masking | powder coat 0.05–0.1 mm → mask threads/mating faces | SM-16 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_sheetmetal_dfm.py min-radius  --thickness 2 --material al6061
python scripts/sinbo_sheetmetal_dfm.py flange      --thickness 2 --radius 2
python scripts/sinbo_sheetmetal_dfm.py hole-bend   --thickness 2 --radius 2 --distance 8 --hole-dia 5
python scripts/sinbo_sheetmetal_dfm.py relief      --thickness 2 --radius 2
python scripts/sinbo_sheetmetal_dfm.py flat        --a 60 --b 40 --thickness 2 --radius 2 --angle 90
python scripts/sinbo_sheetmetal_dfm.py hole        --thickness 2 --dia 1.0
python scripts/sinbo_sheetmetal_dfm.py checklist
python scripts/sinbo_sheetmetal_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo sheet metal DFM review — <part name>

Material: 5052-H32 | T: 2.0 mm | Process: laser + air bend | Std: ISO 2768-m
Verdict: READY / FIX BEFORE QUOTING / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | SM-01 | Inside bend R2 on 6061-T6 T2 → below 2×T = 4 mm | Use R4, or switch to 5052-H32 |
| 2 | WARNING | SM-03 | Hole Ø5 8 mm from bend line → needs ≥ 2.5T+R+d/2 = 9.5 mm | Move hole or add a relief slot |
| 3 | NOTE    | SM-09 | Sharp inside corners in cutout | Add R0.5 |
```

- **BLOCKER** — will crack, collide with the punch/die, or cannot be formed
- **WARNING** — formable but distorting, costly, or a second operation
- **NOTE** — suggestion / nice-to-have

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for laser cut + air-bend fabrication. Confirm
  critical parts with your supplier; material temper and grain direction matter.
- This is a design review aid, not a formal inspection report or certified drawing.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book SM-01 … SM-18 with formulas |
| `references/materials-and-finishes.md` | Sheet alloys, bend radius factors, thicknesses, finishes |
| `references/rfq-checklist.md` | What to send for a quote; cost drivers |

## Provenance

Original content © Sinbo Precision (sinbo-machining.com). Follows the open Agent
Skills convention (agentskills.io / SKILL.md). If you adapt this skill, keep the
attribution and the MIT license notice.