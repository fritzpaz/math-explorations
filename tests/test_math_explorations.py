import math
import unittest

from math_explorations.hardest_pool_shot import exact_shot, find_hardest_position, small_angle_miss
from math_explorations.monkey_bars import build_triangle, diagonal_column, finite_differences
from math_explorations.point_set_topology import (
    burnside_summary,
    is_topology,
    union_counterexample,
)
from math_explorations.rumors_ode import simulate_rumor


class TestMonkeyBars(unittest.TestCase):
    def test_fibonacci_edge_and_constant_differences(self) -> None:
        seq = build_triangle(12)
        # Generation 1 (after implicit 1, 1) is Fibonacci starting at 2: 2, 3, 5, 8, 13, 21, ...
        self.assertEqual(seq[1][:7], [2, 3, 5, 8, 13, 21, 34])
        # Column 3 down-left: 5, 9, 14, 20, 27 -> gaps 4, 5, 6, 7 -> second diff all 1s.
        col3 = diagonal_column(seq, 3, length=6)
        self.assertEqual(col3[:5], [5, 9, 14, 20, 27])
        for col in range(2, 7):
            vals = diagonal_column(seq, col, length=col + 3)
            diffs = finite_differences(vals, col - 1)
            self.assertTrue(all(v == 1 for v in diffs[-1]), f"col {col} did not reach all 1s")


class TestHardestPoolShot(unittest.TestCase):
    def test_exact_geometry_matches_trig_formula(self) -> None:
        length, diameter = 400.0, 28.0
        checked = 0
        for step in range(-60, 61):
            angle = step * math.pi / 3600.0
            for k in range(101):
                d = diameter + (length - diameter) * k / 100.0
                res = exact_shot(d, length, diameter, angle)
                beta = math.asin(d * math.sin(angle) / diameter) - angle
                expected = -(length - d) * math.tan(beta)
                self.assertAlmostEqual(res.miss, expected, places=9)
                checked += 1
        self.assertEqual(checked, 121 * 101)

    def test_small_angle_peak_and_shift(self) -> None:
        near_zero = find_hardest_position(length=400.0, diameter=28.0, angle_deg=0.05)
        self.assertAlmostEqual(near_zero.u, 0.5, places=2)
        large = find_hardest_position(length=400.0, diameter=28.0, angle_deg=3.0)
        self.assertGreater(large.u, 0.5)
        # Small-angle formula peaks at exact midpoint u = 0.5.
        m_mid = small_angle_miss(214.0, 400.0, 28.0, 0.01)
        m_quarter = small_angle_miss(28.0 + 0.25 * 372.0, 400.0, 28.0, 0.01)
        self.assertAlmostEqual(m_quarter / m_mid, 0.75, places=9)


class TestPointSetTopology(unittest.TestCase):
    def test_burnside_355_and_33_classes(self) -> None:
        info = burnside_summary()
        self.assertEqual(info["labeled_topologies"], 355)
        self.assertEqual(info["fixed_pairs"], 792)
        self.assertEqual(info["homeomorphism_classes"], 33)
        self.assertEqual(
            info["by_cycle_type"],
            {
                "Identity": (1, 355),
                "One swap": (6, 51),
                "Two disjoint swaps": (3, 19),
                "3-cycle": (8, 7),
                "4-cycle": (6, 3),
            },
        )

    def test_union_counterexample_and_intersection_closure(self) -> None:
        tau1, tau2, union_fam, inter_fam = union_counterexample()
        self.assertTrue(is_topology(tau1))
        self.assertTrue(is_topology(tau2))
        self.assertFalse(is_topology(union_fam))
        self.assertTrue(is_topology(inter_fam))


class TestRumorsODE(unittest.TestCase):
    def test_conservation_and_bounds_across_grid(self) -> None:
        for forget_days in range(1, 21):
            for q_idx in range(21):
                history = simulate_rumor(convincing_share=q_idx / 20.0, forget_days=float(forget_days))
                self.assertEqual(len(history), 41)
                for rec in history:
                    self.assertAlmostEqual(sum(rec.derivatives), 0.0, places=12)
                    self.assertAlmostEqual(rec.u + rec.t + rec.s + rec.f, 1.0, places=12)
                    for val in (rec.u, rec.t, rec.s, rec.f):
                        self.assertGreaterEqual(val, 0.0)
                        self.assertLessEqual(val, 1.0)

    def test_rk4_agrees_closely_with_euler(self) -> None:
        euler = simulate_rumor(convincing_share=0.5, forget_days=7.0, method="euler")
        rk4 = simulate_rumor(convincing_share=0.5, forget_days=7.0, method="rk4")
        self.assertLess(abs(euler[-1].heard - rk4[-1].heard), 5)


if __name__ == "__main__":
    unittest.main()
