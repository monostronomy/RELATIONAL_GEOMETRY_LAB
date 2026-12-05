"""Rational enclosures and geometric regression checks for CP-004 (MIT)."""

import unittest
from fractions import Fraction as Q
from math import isqrt, sqrt

from experiments import cp002 as model


def sqrt_bounds(n: int) -> tuple[Q, Q]:
    scale = 10**25
    lower = isqrt(n * scale**2)
    return Q(lower, scale), Q(lower + 1, scale)


sqrt2_lo, sqrt2_hi = sqrt_bounds(2)
sqrt3_lo, sqrt3_hi = sqrt_bounds(3)
rho_lo = (3 - 2 * sqrt2_hi) * (2 + sqrt3_lo)
rho_hi = (3 - 2 * sqrt2_lo) * (2 + sqrt3_hi)
a_lo, a_hi = 1 / (sqrt3_hi + rho_hi), 1 / (sqrt3_lo + rho_lo)
b_lo, b_hi = a_lo * rho_lo, a_hi * rho_hi


class BarrierCertificate(unittest.TestCase):
    def test_boundary_and_interior_minimum(self) -> None:
        # Energy decreases with T = 8a + 5b at the optimal edge contact.
        t_lo, t_hi = 8 * a_lo + 5 * b_lo, 8 * a_hi + 5 * b_hi
        self.assertTrue(0 < rho_lo < rho_hi < 1)
        self.assertGreater(64 + 299 * rho_lo - 170 * rho_hi**2, 0)
        self.assertTrue(0 < 15 * b_lo / t_hi < 15 * b_hi / t_lo < 2)
        self.assertLess(a_hi, Q(".42152"))
        self.assertLess(b_hi, Q(".26991"))
        self.assertGreater(t_lo**2 / 30, Q("0.743"))
        self.assertGreater(Q(3, 2) - t_hi**2 / 15, Q("0.01370953871223"))
        self.assertLess(Q(3, 2) - t_lo**2 / 15, Q("0.01370953871225"))

        # On the symmetric kite path, v = 1/8 lies below both endpoints in M.
        product, c = Q(7, 64), Q(17, 10)
        sides = 2 * a_hi**2 * (2 + c / 2) / (1 + c / 2 + c**2 * product / 4)
        diagonals = b_hi**2 / (1 - c / 4) + b_hi**2 / (1 - c * product)
        self.assertLess(sides + diagonals, Q("0.742"))

    def test_triangle_path(self) -> None:
        slope_lo, slope_hi = 3 - 4 / sqrt3_lo, 3 - 4 / sqrt3_hi
        f_lo = (16 + 10 * rho_lo) / 3
        j_lo = (Q(8, 5) + rho_lo) * slope_lo - rho_hi
        y_lo = 2 * rho_lo / (1 + 2 / sqrt3_lo)
        self.assertGreater(min(f_lo, j_lo, y_lo, slope_lo), 0)
        target = Q(743, 1000)
        # Coefficient-wise lower bounds for a²(f + Jz + Yz²)² - target * D.
        bounds = (
            a_lo**2 * f_lo**2 - target * Q(40, 3),
            2 * a_lo**2 * f_lo * j_lo - target * (8 * slope_hi - Q(8, 3)),
            a_lo**2 * (j_lo**2 + 2 * f_lo * y_lo)
            - target * (3 * slope_hi**2 - 2 * slope_lo + 3),
            2 * a_lo**2 * j_lo * y_lo,
            a_lo**2 * y_lo**2,
        )
        for degree, (lower, threshold) in enumerate(
            zip(bounds, (0, Q(".28"), Q("-.545"), Q(".19"), 0), strict=True)
        ):
            with self.subTest(degree=degree):
                self.assertGreater(lower, threshold)
        end = Q(".58")
        self.assertLess(1 / sqrt3_lo, end)
        self.assertLess(-Q(".545") + 2 * Q(".19") * end, 0)
        self.assertGreater(Q(".28") - Q(".545") * end + Q(".19") * end**2, 0)

    def test_kite_and_compulsory_section(self) -> None:
        lo, hi = Q(".60247009806405783936"), Q(".60247009806405783938")
        # The positive root equation is strictly decreasing before squaring.
        self.assertTrue(Q(1, 2) < lo < hi < 1)
        self.assertGreater(8 * lo * (1 - lo) ** 2, rho_hi**2 * (1 + lo**2) ** 2)
        self.assertLess(8 * hi * (1 - hi) ** 2, rho_lo**2 * (1 + hi**2) ** 2)
        m_lo = 4 * a_lo**2 * (2 + (lo - 1) ** 3) / (1 + hi**2) ** 2
        m_hi = 4 * a_hi**2 * (2 + (hi - 1) ** 3) / (1 + lo**2) ** 2
        self.assertGreater(m_lo, Q(".741"))
        self.assertLess(m_hi, Q(".742"))
        self.assertGreater(Q(3, 2) - 2 * m_hi, Q(".01774748393172"))
        self.assertLess(Q(3, 2) - 2 * m_lo, Q(".01774748393174"))

        c_lo, c_hi = 4 * lo / (2 - lo), 4 * hi / (2 - hi)
        p_lo, p_hi = 2 * lo - 1, 2 * hi - 1  # p = c V at the compulsory section.
        self.assertTrue(0 < p_lo < p_hi < 1)
        self.assertTrue(0 < c_lo < c_hi < 4)
        side_sum = (2 + c_hi - 2 * p_lo) / ((1 - p_hi) ** 2 + c_lo)
        corner = a_hi**2 * (side_sum + 2 / (1 + p_lo)) + 2 * b_hi**2 / (1 - p_hi)
        self.assertLess(corner, Q(".729"))
        self.assertLess(a_hi**2 + (a_hi + b_hi) ** 2, Q(".657"))

        # Evaluate the attaining corner before substituting the root equation.
        corner_lo = 2 * a_lo**2 * (2 + c_lo / 2) / (1 + c_hi / 2 + c_hi * p_hi / 4)
        corner_hi = 2 * a_hi**2 * (2 + c_hi / 2) / (1 + c_lo / 2 + c_lo * p_lo / 4)
        corner_lo += b_lo**2 / (1 - c_lo / 4) + b_lo**2 / (1 - p_lo)
        corner_hi += b_hi**2 / (1 - c_hi / 4) + b_hi**2 / (1 - p_hi)
        self.assertLessEqual(max(m_lo, corner_lo), min(m_hi, corner_hi))

    def test_rewards_from_site_coordinates(self) -> None:
        width_radius, pair_radius = sqrt(2 / 3), model.K * (1 + sqrt(2))
        t = (model.ROOT3 / 2 - width_radius) / (pair_radius - width_radius)

        def score(upper: float, lower: float) -> float:
            points = (-1 + 0j, 1 + 0j, upper * 1j, lower * 1j)
            inertia, width, distance_sum = model.statistics(points)
            reward = (1 - t) * 2 * width / model.ROOT3 + t * model.K * distance_sum
            return reward**2 / (4 * inertia)

        self.assertAlmostEqual(score(model.ROOT3, 1 / model.ROOT3), 0.75)
        self.assertAlmostEqual(score(1, -1), 0.75)
        self.assertAlmostEqual(score(4 / 3, 0), 0.7431452306438793, delta=2e-14)
        eta = 0.6024700980640578
        diagonal = 2 / (2 - eta)
        v_star = (1 - sqrt(2 / eta) * (1 - eta)) / 2
        upper, lower = (1 - v_star) * diagonal, -v_star * diagonal
        self.assertAlmostEqual(upper, 1.23381804, delta=5e-9)
        self.assertAlmostEqual(lower, -0.19727835, delta=5e-9)
        m_star = score(upper, lower)
        self.assertAlmostEqual(m_star, 0.7411262580341366, delta=2e-14)

        for step in range(9):
            z = step / (8 * model.ROOT3)
            self.assertGreater(score(4 / 3 + (3 - 4 / model.ROOT3) * z, z), 0.743)
            v = step / 16
            # Any tested length gives a lower bound on the optimized kite score.
            best_sample = max(
                score((1 - v) * (i / 256), -v * (i / 256)) for i in range(320, 513)
            )
            self.assertGreater(best_sample, m_star)
