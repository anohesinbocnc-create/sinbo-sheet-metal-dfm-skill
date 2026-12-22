# Sinbo Precision — Sheet Metal DFM Rule Book

Rule IDs `SM-01` … `SM-18`. Values are general shop defaults for **laser cut + press
brake (air bending)** sheet metal. Always confirm critical cases with your supplier.

**Severity scale:** `BLOCKER` = will crack / cannot be formed as drawn ·
`WARNING` = formable but distortion, cost or extra operation · `NOTE` = suggestion.

Symbols: **T** = sheet thickness · **R** = inside bend radius · **θ** = bend angle ·
**K** = K-factor.

---

## Geometry

### SM-01 — Minimum inside bend radius

| Material | Min R / T | Notes |
|---|---|---|
| Mild steel (SPCC / CRS) | 1.0 × T | easy to bend |
| Stainless 304 / 316 | 1.0 × T | work-hardens; more springback |
| Aluminium 5052-H32 | 0.5–1.0 × T | best general-purpose aluminium for bending |
| Aluminium 6061-T6 | **2.0–3.0 × T** | cracks at tight bends — use 5052 or annealed |
| Aluminium 6063 | 1.5 × T | extrusion alloy |
| Copper / brass | 0.5–1.0 × T | soft, easy |
| Titanium | 2.5 × T | slow, expensive |

Rule: default **R ≥ 1×T**; for **6061-T6 use R ≥ 2×T**.
**Fix:** increase R; or use a more bendable alloy; or anneal before bending.

### SM-02 — Minimum flange length

- Minimum flange **L ≥ 4×T + R** (enough for the punch to form without slipping).
- Very short flanges can be made with special tooling — flag it as a cost / risk.
- **Fix:** extend the flange or make it a tab.

### SM-03 — Hole distance to bend

- Distance from the **hole edge** to the bend tangent line ≥ **2.5×T + R**.
- Distance from the **hole centre** ≥ 2.5×T + R + hole Ø / 2.
- Closer holes stretch / ovalise when bent; punch pins leave marks.
- **Fix:** move the hole, cut a relief slot, or drill after bending (extra op).

### SM-04 — Bend relief

- Where two bends meet (inside corner of a U or box): add a relief notch.
- Relief **width ≥ T** (min 1.0 mm), **depth ≥ R + 1.5×T** measured from the bend line.
- Without relief the corner tears or puckers.
- **Fix:** add a round-ended slot relief at the intersection.

### SM-05 — Minimum hole and slot size

| Cut method | Min hole Ø | Min slot width |
|---|---|---|
| Laser (most common) | max(0.8 mm, 1.0×T) | 1.5×T (min 1.0 mm) |
| Turret punch | 1.0×T | 1.0×T |
| Waterjet | 1.0–1.5×T | 1.2×T |

- Long slot length-to-width: keep length ≤ 10× width for clean dross-free cuts.
- **Fix:** enlarge, or use a plasma/waterjet if smaller is unavoidable.

### SM-06 — Edge distance

- Hole centre ≥ **2×T** from any cut edge (min 2 mm) — otherwise the edge pulls in
  and the hole distorts.
- For nutsert / rivet holes follow the insert maker's sheet.

### SM-07 — Bend count, direction and sequence

- Each **new bend direction** is a new press-brake setup → cost.
- Bends in the same direction can share one setup; 4 bends is a typical simple box.
- Design the bend sequence so the part can flip without hitting the punch.
- Avoid bends too close together (less than **2×T** apart) — tooling collision.
- **Fix:** consolidate bends; avoid opposite-side bends near each other.

### SM-08 — Tolerances

| Feature | Typical | Tight (adds cost) |
|---|---|---|
| Laser cut length | ±0.1 mm (≤500 mm) | ±0.05 mm |
| Laser cut diameter | ±0.1 mm | ±0.05 mm |
| Bend position | ±0.3 mm | ±0.15 mm |
| Bend angle | ±0.5° | ±0.25° |
| Linear (general) | ISO 2768-m | ISO 2768-f |

Springback and sheet thickness variation make bend dimensions softer than cut
dimensions — call out what really matters.

### SM-09 — Cutout corners

- Inside corners of cutouts need **R ≥ 0.5 mm**; a sharp corner is a notch and a crack
  starter, and laser cutting can't produce a perfect 0.
- **Fix:** add corner radius (≥ 0.5 mm or 0.5×T).

### SM-10 — Threads and inserts in sheet

- Tapping directly in sheet needs **≥ 3 full threads** engagement:
  T ≥ 0.8×D(coarse) ≈ 1.5 mm for M3; T ≥ 2 mm for M5.
- Below that use a **PEM / clinch insert**, **weld nut** or **rivet nut**.
- Inserts need a flat area and can't be too close to a bend (follow maker's drawing).
- **Fix:** add an insert; or thicken locally with a formed boss / tab.

### SM-11 — Special features

| Feature | Guideline |
|---|---|
| Countersink | needs T ≥ 1.2× sink depth, else thin out; avoid on thin sheet |
| Counterbore | needs T ≥ flange depth + 0.5 mm; use a bolt through with a washer instead |
| Louvres / dimples | one setup each — only if volume justifies |
| Blank bend / hem | R ≥ 0.5×T, T ≤ 2 mm |
| Embossed thread boss | needs drawing flat area around it |

### SM-12 — Welding and joining

- Spot / MIG weld positions must be reachable with the electrode / gun.
- Weld draw (distortion) pulls the part — leave a machining / straightening allowance.
- Weld seams on visible faces need cleanup; state "grind flush" if needed.

---

## Flat pattern

### SM-13 — Bend allowance and deduction

Bend allowance (arc length on the neutral axis):

$$BA = \theta_{rad} \times (R + K \cdot T) = \frac{\pi\theta_{deg}}{180} \times (R + K \cdot T)$$

Bend deduction (for outside dimensions A and B):

$$BD = 2(R + T)\tan\frac{\theta}{2} - BA$$

For a 90° bend: $BD = 2(R + T) - BA$ · flat length $L = A + B - BD$ plus the outside
dimensions of the other legs (minus one BD per bend).

- **K-factor** — default **0.40** for air bending (range ~0.33–0.50).
  K is lower for tight radius/thick sheet. Confirm the shop's K before final DXF.
- Bend dimension convention on the drawing: either outside or inside dimension — state
  which. The flat pattern changes with the convention.
- **Grain direction**: bend perpendicular to the rolling direction to avoid cracking.
- Hole / slot positions in the flat pattern shift after bending → put critical holes
  after the bend or compensate.

### SM-14 — Flat pattern cut corners / lead-ins

- Add laser lead-ins outside the part; add skeleton bridges for small parts to stop
  them falling through the slats.

---

## Stock, finish and handling

### SM-15 — Standard sheet thickness (mm)

0.5 · 0.6 · 0.8 · 1.0 · 1.2 · 1.5 · 2.0 · 2.5 · 3.0 · 4.0 · 5.0 · 6.0 mm
(supplier stock varies — design to a standard gauge.)

### SM-16 — Surface finish

| Finish | Build per surface | Notes |
|---|---|---|
| As cut + deburr | — | default |
| Powder coat | ~0.05–0.1 mm | mask threads, bores, mating faces; affects fits |
| Bead blast | matte | before anodize / powder |
| Anodize (Al) | ~0.005–0.025 mm | mask threads / fits or re-tap |
| Zinc plating (steel) | ~0.005–0.01 mm | — |
| E-coat / paint | ~0.02–0.05 mm | — |
| Brushed / polished | — | cosmetic, add cost |

- **Fix:** state masking and which faces are cosmetic vs functional.

### SM-17 — Edge deburr

- Laser cut edges are sharp — specify deburr or note "break edges" (0.2–0.3 mm).
- Internal cut edges on visible parts should be cleaned.

### SM-18 — Assembly points

- Self-fixture tabs / slots help welding and assembly alignment — but a tab needs its
  own relief radius (SM-09).
- Hinge / pivot pins through sheet: use a boss or weld a spacer so the pin doesn't
  shear the thin edge.
- Consider rivnuts instead of weld nuts for field-service parts.

---

## Cost notes

Sheet metal price is driven by:

1. **Material** — sheet cost, thickness, alloy, buy-to-size.
2. **Cutting time** — perimeter length, holes, thickness, laser vs punch.
3. **Number of bends / setups** — every bend direction is a press-brake setup.
4. **Welding & assembly** — jigging, grinding, inserts.
5. **Finish** — powder coat / anodize / plating + masking.
6. **Quantity** — laser programming and jigging amortised.

Cheapest wins: fewer bends, same bend direction, bigger corner radii, holes away from
bends, standard gauge, avoid weld metal work when a bend or rivet will do.

> AI生成
