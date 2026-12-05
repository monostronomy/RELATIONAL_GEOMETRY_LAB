"""Exact rational enclosures used in the CP-004 energy barrier proof (MIT)."""

import unittest
from fractions import Fraction as Q
from math import isqrt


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

    def test_kite_and_compulsory_section(self) -> None:
        lo, hi = Q(".60247009806405783936"), Q(".60247009806405783938")
        # The positive root equation is strictly decreasing before squaring.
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
