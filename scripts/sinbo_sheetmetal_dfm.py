#!/usr/bin/env python3
"""
sinbo_sheetmetal_dfm.py — quick sheet-metal DFM calculators (laser cut + press brake).

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_sheetmetal_dfm.py min-radius --thickness 2 --material al6061
    python sinbo_sheetmetal_dfm.py flange     --thickness 2 --radius 2
    python sinbo_sheetmetal_dfm.py hole-bend  --thickness 2 --radius 2 --distance 8 --hole-dia 5
    python sinbo_sheetmetal_dfm.py relief     --thickness 2 --radius 2
    python sinbo_sheetmetal_dfm.py flat       --a 60 --b 40 --thickness 2 --radius 2 --angle 90
    python sinbo_sheetmetal_dfm.py hole       --thickness 2 --dia 1.0
    python sinbo_sheetmetal_dfm.py checklist
    python sinbo_sheetmetal_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys

# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

# Minimum inside bend radius as a multiple of thickness T
MIN_R_FACTOR = {
    "crs": 1.0,
    "steel": 1.0,
    "stainless": 1.0,
    "al6061": 2.0,
    "al5052": 0.5,
    "al3003": 0.5,
    "copper": 0.5,
    "brass": 0.5,
    "titanium": 2.5,
}

MATERIAL_ALIASES = {
    "crs": "crs", "spcc": "crs", "dc01": "crs", "1018": "crs", "mild-steel": "crs",
    "steel": "steel", "hrs": "steel", "q235": "steel", "a36": "steel",
    "stainless": "stainless", "ss": "stainless", "ss304": "stainless", "304": "stainless",
    "ss316": "stainless", "316": "stainless",
    "al": "al6061", "al6061": "al6061", "6061": "al6061", "al6061-t6": "al6061",
    "al5052": "al5052", "5052": "al5052", "al3003": "al3003", "3003": "al3003",
    "copper": "copper", "cu": "copper", "brass": "brass", "titanium": "titanium", "ti": "titanium",
}

STANDARD_THICKNESS = [0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0]
STANDARD_RADIUS = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0]

DEFAULT_K = 0.40

CHECKLIST = [
    ("SM-01", "Inside bend radius", "≥ 1×T (6061-T6: 2×T)"),
    ("SM-02", "Flange length", "≥ 4×T + R"),
    ("SM-03", "Hole edge to bend line", "≥ 2.5×T + R"),
    ("SM-04", "Bend relief at inside corners", "width ≥ T (min 1 mm), depth ≥ R + 1.5T"),
    ("SM-05", "Hole / slot minimum size", "hole Ø ≥ T (min 0.8 mm), slot ≥ 1.5×T"),
    ("SM-06", "Edge distance", "hole centre ≥ 2×T from edge"),
    ("SM-07", "Bend count / direction", "≤ 4 bends, same-direction groups"),
    ("SM-08", "Tolerance class", "laser ±0.1 mm, bend ±0.5° / ±0.3 mm"),
    ("SM-09", "Sharp cutout corners", "radius ≥ 0.5 mm"),
    ("SM-10", "Tapped / insert on thin sheet", "insert when T < 2×D"),
    ("SM-13", "Flat pattern / K-factor", "K ≈ 0.40 default; check grain"),
    ("SM-16", "Finish & masking", "mask threads / mating faces"),
]


def _r(x: float, nd: int = 2) -> float:
    return round(float(x), nd)


def _material(m: str) -> str:
    key = (m or "crs").strip().lower().replace(" ", "-")
    if key not in MATERIAL_ALIASES:
        raise SystemExit(f"unknown material '{m}' (e.g. crs, steel, stainless, al5052, al6061, copper, brass, titanium)")
    return MATERIAL_ALIASES[key]


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def min_radius(thickness: float, material: str = "crs") -> dict:
    if thickness <= 0:
        raise SystemExit("thickness must be > 0")
    mat = _material(material)
    factor = MIN_R_FACTOR[mat]
    r = factor * thickness
    std = next((x for x in STANDARD_RADIUS if x >= r), STANDARD_RADIUS[-1])
    warnings = []
    if mat == "al6061":
        warnings.append("6061-T6 cracks at tight bends — use R ≥ 2×T, 5052-H32, or annealed material")
    return {
        "material": mat,
        "thickness_mm": _r(thickness),
        "factor": factor,
        "min_inside_radius_mm": _r(r),
        "suggested_standard_radius_mm": _r(std, 1),
        "warnings": warnings,
    }


def flange(thickness: float, radius: float, flange: float | None = None) -> dict:
    if thickness <= 0 or radius < 0:
        raise SystemExit("thickness must be > 0 and radius ≥ 0")
    min_flange = 4.0 * thickness + radius
    out = {
        "thickness_mm": _r(thickness),
        "inside_radius_mm": _r(radius),
        "min_flange_length_mm": _r(min_flange, 1),
        "warnings": [],
    }
    if flange is not None:
        out["given_flange_mm"] = _r(flange)
        if flange < min_flange:
            out["warnings"].append(
                f"flange {flange:g} mm < min 4×T+R = {min_flange:g} mm — short flanges need special tooling")
    return out


def hole_bend(thickness: float, radius: float, distance: float, hole_dia: float) -> dict:
    """distance = hole centre to the bend line (mm)."""
    if thickness <= 0 or hole_dia <= 0 or distance < 0 or radius < 0:
        raise SystemExit("invalid input")
    edge_rule = 2.5 * thickness + radius
    centre_rule = edge_rule + hole_dia / 2.0
    ok = distance >= centre_rule
    return {
        "thickness_mm": _r(thickness),
        "inside_radius_mm": _r(radius),
        "hole_dia_mm": _r(hole_dia),
        "centre_distance_mm": _r(distance),
        "min_edge_distance_mm": _r(edge_rule),
        "min_centre_distance_mm": _r(centre_rule),
        "verdict": "ok" if ok else "too close",
        "warnings": [] if ok else [
            f"hole centre {distance:g} mm from bend line < required {centre_rule:g} mm "
            f"(2.5T + R + d/2) — hole will distort; move it or drill after bending"],
    }


def relief(thickness: float, radius: float) -> dict:
    if thickness <= 0 or radius < 0:
        raise SystemExit("invalid input")
    width = max(1.0, thickness)
    depth = radius + 1.5 * thickness
    return {
        "thickness_mm": _r(thickness),
        "inside_radius_mm": _r(radius),
        "min_relief_width_mm": _r(width, 1),
        "min_relief_depth_mm": _r(depth, 1),
    }


def flat(a: float, b: float, thickness: float, radius: float,
         angle: float = 90.0, k: float = DEFAULT_K) -> dict:
    if thickness <= 0 or radius < 0 or not (0 < angle < 180):
        raise SystemExit("invalid input")
    if not (0.1 <= k <= 0.6):
        raise SystemExit("K-factor should be between 0.1 and 0.6 (default 0.40)")
    th = math.radians(angle)
    ba = th * (radius + k * thickness)
    bd = 2.0 * (radius + thickness) * math.tan(th / 2.0) - ba
    length = a + b - bd
    return {
        "angle_deg": _r(angle, 1),
        "thickness_mm": _r(thickness),
        "inside_radius_mm": _r(radius),
        "k_factor": _r(k, 2),
        "bend_allowance_mm": _r(ba, 2),
        "bend_deduction_mm": _r(bd, 2),
        "flat_length_mm": _r(length, 2),
        "outside_segments_mm": [_r(a), _r(b)],
        "warnings": [],
    }


def hole(thickness: float, dia: float) -> dict:
    if thickness <= 0 or dia <= 0:
        raise SystemExit("invalid input")
    min_dia = max(0.8, 1.0 * thickness)
    ok = dia >= min_dia
    return {
        "thickness_mm": _r(thickness),
        "hole_dia_mm": _r(dia),
        "min_laser_hole_mm": _r(min_dia),
        "verdict": "ok" if ok else "too small",
        "warnings": [] if ok else [
            f"Ø{dia:g} hole < laser minimum {min_dia:g} mm (max(0.8, 1×T)) — "
            f"enlarge or use a different cut process"],
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text: str) -> None:
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="sinbo_sheetmetal_dfm.py",
                                description="Sinbo Precision — sheet metal DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("min-radius", "minimum inside bend radius for a material")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--material", default="crs")

    s = add("flange", "minimum flange length")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)
    s.add_argument("--flange", type=float, default=None)

    s = add("hole-bend", "hole centre distance to bend line")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)
    s.add_argument("--distance", type=float, required=True)
    s.add_argument("--hole-dia", type=float, required=True)

    s = add("relief", "bend relief width and depth")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)

    s = add("flat", "bend allowance, bend deduction and flat length")
    s.add_argument("--a", type=float, required=True)
    s.add_argument("--b", type=float, required=True)
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)
    s.add_argument("--angle", type=float, default=90.0)
    s.add_argument("--k", type=float, default=DEFAULT_K)

    s = add("hole", "minimum laser-cut hole check")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--dia", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "min-radius":
        r = min_radius(args.thickness, args.material)
        lines = [f"{r['material']} · T {r['thickness_mm']:g} mm → min inside radius R{r['min_inside_radius_mm']:g} "
                 f"({r['factor']:g}×T) → suggested standard R{r['suggested_standard_radius_mm']:g}"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "flange":
        r = flange(args.thickness, args.radius, args.flange)
        lines = [f"min flange = 4×T + R = {r['min_flange_length_mm']:g} mm "
                 f"(T {r['thickness_mm']:g}, R {r['inside_radius_mm']:g})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "hole-bend":
        r = hole_bend(args.thickness, args.radius, args.distance, args.hole_dia)
        lines = [f"hole Ø{r['hole_dia_mm']:g} centre {r['centre_distance_mm']:g} mm from bend line → "
                 f"{r['verdict'].upper()} (need ≥ {r['min_centre_distance_mm']:g} mm centre / "
                 f"≥ {r['min_edge_distance_mm']:g} mm edge)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "relief":
        r = relief(args.thickness, args.radius)
        _emit(args, r, f"bend relief ≥ {r['min_relief_width_mm']:g} mm wide × "
                       f"{r['min_relief_depth_mm']:g} mm deep (round-ended slot)")
        return 0

    if args.cmd == "flat":
        r = flat(args.a, args.b, args.thickness, args.radius, args.angle, args.k)
        lines = [f"θ {r['angle_deg']:g}° · T {r['thickness_mm']:g} · R {r['inside_radius_mm']:g} · K {r['k_factor']:g}",
                 f"bend allowance {r['bend_allowance_mm']:g} mm · bend deduction {r['bend_deduction_mm']:g} mm",
                 f"flat length = {r['outside_segments_mm'][0]:g} + {r['outside_segments_mm'][1]:g} − "
                 f"{r['bend_deduction_mm']:g} = {r['flat_length_mm']:g} mm"]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "hole":
        r = hole(args.thickness, args.dia)
        lines = [f"Ø{r['hole_dia_mm']:g} in T{r['thickness_mm']:g} → {r['verdict'].upper()} "
                 f"(min laser hole {r['min_laser_hole_mm']:g} mm)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<7} {name:<28} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo sheet metal quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({
            "min_r_factor": MIN_R_FACTOR, "standard_thickness_mm": STANDARD_THICKNESS,
            "standard_radius_mm": STANDARD_RADIUS, "default_k": DEFAULT_K,
        }, indent=2)); return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())