# Example — Sinbo sheet metal DFM review

**Input prompt:** "Review this sheet metal bracket for manufacturability: 6061-T6 aluminium,
2.0 mm thick, laser cut + press brake, 90° bends, inside bend R2, one hole Ø5 located 8 mm
from a bend line (centre), flange 8 mm, one M4 tapped hole in the sheet."

**Calculator runs**

```text
$ python3 scripts/sinbo_sheetmetal_dfm.py min-radius --thickness 2 --material al6061
al6061 · T 2 mm → min inside radius R4 (2×T) → suggested standard R4
WARNING: 6061-T6 cracks at tight bends — use R ≥ 2×T, 5052-H32, or annealed material

$ python3 scripts/sinbo_sheetmetal_dfm.py hole-bend --thickness 2 --radius 2 --distance 8 --hole-dia 5
hole Ø5 centre 8 mm from bend line → TOO CLOSE (need ≥ 9.5 mm centre / ≥ 7 mm edge)

$ python3 scripts/sinbo_sheetmetal_dfm.py flange --thickness 2 --radius 2 --flange 8
min flange = 4×T + R = 10 mm
WARNING: flange 8 mm < min 4×T+R = 10 mm — short flanges need special tooling
```

**Output**

## Sinbo sheet metal DFM review — bracket

Material: 6061-T6 | T: 2.0 mm | Process: laser + air bend | Std: ISO 2768-m
Verdict: **FIX BEFORE QUOTING**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | SM-01 | Inside bend R2 < 2×T = 4 mm for 6061-T6 | Use R4, or switch to 5052-H32 (which allows R1) |
| 2 | WARNING | SM-03 | Ø5 hole centre 8 mm from bend line < 9.5 mm required | Move the hole to ≥ 9.5 mm from the bend line |
| 3 | WARNING | SM-02 | Flange 8 mm < 4×T + R = 10 mm | Extend the flange to ≥ 10 mm |
| 4 | WARNING | SM-10 | M4 tapped hole in 2 mm sheet (≈ 0.5×D) | Use a PEM / clinch insert (or weld nut) |
| 5 | NOTE | SM-09 | Cutout corners not specified | Add R0.5 min |
| 6 | NOTE | SM-16 | Finish not specified | State finish + masking (threads/inserts) |

**Cost hints:** choosing 5052-H32 removes the tight-radius risk and is cheaper to bend.
Fixing #2–#3 avoids a second op (drill-after-bend) and special tooling.

> General shop defaults — confirm with your supplier before release.

> AI生成
