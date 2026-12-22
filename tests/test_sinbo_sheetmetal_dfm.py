"""Tests for scripts/sinbo_sheetmetal_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_sheetmetal_dfm as sdf  # noqa: E402


class TestMinRadius(unittest.TestCase):
    def test_6061_needs_2t(self):
        r = sdf.min_radius(2, "al6061")
        self.assertEqual(r["min_inside_radius_mm"], 4.0)
        self.assertTrue(r["warnings"])

    def test_crs_1t(self):
        r = sdf.min_radius(2, "crs")
        self.assertEqual(r["min_inside_radius_mm"], 2.0)
        self.assertEqual(r["warnings"], [])

    def test_5052_soft(self):
        r = sdf.min_radius(2, "al5052")
        self.assertEqual(r["min_inside_radius_mm"], 1.0)

    def test_suggested_radius_standard(self):
        r = sdf.min_radius(3, "crs")
        self.assertEqual(r["min_inside_radius_mm"], 3.0)
        self.assertEqual(r["suggested_standard_radius_mm"], 3.0)


class TestFlangeRelief(unittest.TestCase):
    def test_flange_rule(self):
        self.assertEqual(sdf.flange(2, 2)["min_flange_length_mm"], 10.0)

    def test_flange_warns(self):
        r = sdf.flange(2, 2, flange=6)
        self.assertTrue(r["warnings"])

    def test_relief(self):
        r = sdf.relief(2, 2)
        self.assertEqual(r["min_relief_width_mm"], 2.0)
        self.assertEqual(r["min_relief_depth_mm"], 5.0)

    def test_relief_min_width_floor(self):
        self.assertEqual(sdf.relief(0.8, 1.0)["min_relief_width_mm"], 1.0)


class TestHoleBend(unittest.TestCase):
    def test_too_close(self):
        r = sdf.hole_bend(2, 2, 8, 5)
        self.assertEqual(r["verdict"], "too close")
        self.assertEqual(r["min_centre_distance_mm"], 9.5)
        self.assertTrue(r["warnings"])

    def test_ok(self):
        r = sdf.hole_bend(2, 2, 10, 5)
        self.assertEqual(r["verdict"], "ok")
        self.assertEqual(r["warnings"], [])


class TestFlat(unittest.TestCase):
    def test_flat_90(self):
        r = sdf.flat(60, 40, 2, 2, 90, 0.4)
        self.assertAlmostEqual(r["bend_allowance_mm"], 4.40, places=2)
        self.assertAlmostEqual(r["bend_deduction_mm"], 3.60, places=2)
        self.assertAlmostEqual(r["flat_length_mm"], 96.40, places=2)

    def test_flat_angle_120(self):
        r = sdf.flat(50, 30, 1.5, 1.5, 120, 0.4)
        self.assertGreater(r["flat_length_mm"], 0)

    def test_bad_k(self):
        with self.assertRaises(SystemExit):
            sdf.flat(60, 40, 2, 2, 90, 0.9)


class TestHole(unittest.TestCase):
    def test_too_small(self):
        r = sdf.hole(2, 1.0)
        self.assertEqual(r["verdict"], "too small")
        self.assertEqual(r["min_laser_hole_mm"], 2.0)

    def test_ok(self):
        self.assertEqual(sdf.hole(2, 2.0)["verdict"], "ok")

    def test_min_floor(self):
        self.assertEqual(sdf.hole(0.5, 0.8)["min_laser_hole_mm"], 0.8)


class TestCLI(unittest.TestCase):
    def test_flat_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdf.main(["flat", "--a", "60", "--b", "40", "--thickness", "2",
                           "--radius", "2", "--angle", "90", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["flat_length_mm"], 96.4)

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdf.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("SM-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()