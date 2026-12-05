"""Exact perturbation coefficient checks for CP-006 (SPDX-License-Identifier: MIT)."""

from fractions import Fraction as Q
import unittest


def sideband_inverse(target_squared: Q, partner_squared: Q) -> Q:
    """Sum the two resolvents at target frequency shifted by ±1 in field phase."""
    offset = partner_squared - target_squared - 1
    return 2 * offset / (offset**2 - 4 * target_squared)


class ExactStandingWaveCoefficients(unittest.TestCase):
    def test_five_half_period_shifts(self) -> None:
        # Each unfolded phase frequency is t*sqrt(d). The listed expected
        # half-return shifts are divided by sqrt(d) to keep arithmetic rational.
        shear, spatial, field = Q(1, 16), Q(1, 8), Q(7, 4)
        clock_shift = Q(-488, 93)
        modes = (
            ("shear", 1, Q(1, 4), Q(1, 3), [(field, Q(1, 24))], Q(1555, 84816)),
            ("breathing", 2, Q(1, 4), Q(2, 3), [(Q(1), Q(1, 3))], Q(91, 1488)),
            ("centroid", 2, Q(1, 4), Q(8, 3), [(field, Q(1, 6))], Q(4643, 10416)),
            ("parallel", 7, Q(1, 2), Q(-40, 3),
             [(shear, Q(1, 24)), (spatial, Q(1, 6))], Q(-48077, 296856)),
            ("perpendicular", 7, Q(1, 2), Q(-40, 3), [], Q(-193, 5208)),
        )
        for label, d, t, mean_stiffness, partners, expected in modes:
            with self.subTest(branch=label):
                squared = d * t**2
                direct = (mean_stiffness - squared * clock_shift) / 8
                indirect = sum(coupling * sideband_inverse(squared, partner) / 4
                               for partner, coupling in partners)
                self.assertEqual((direct - indirect) / (4 * d * t), expected)

    def test_fixed_energy_twist_and_shear_coupling(self) -> None:
        omega_squared = Q(8)
        coupling_squared = 16 / (3 * omega_squared)
        # Multiply the radial twist's quartic coefficient by omega^3.
        radial = -Q(2, 3) + 3 * coupling_squared / (4 * (4 * omega_squared - 1))
        self.assertEqual(radial, Q(-121, 186))

        # Eliminate the outer internal oscillator forced at omega ± nu.
        nu_squared = Q(1, 2)
        omega_nu = Q(2)
        offset = 14 - omega_squared - nu_squared
        paired = 2 * offset / (offset**2 - 4 * omega_nu**2)
        mixed = Q(1, 3) - Q(1, 6) - Q(8, 3) * paired / (4 * omega_nu)
        self.assertEqual(mixed, Q(-31, 342))
        clock_self = Q(-61, 186)
        ratio = Q(1, 4)
        self.assertEqual((mixed - 2 * ratio * clock_self) / 2, Q(1555, 42408))
        # The comparison is per radian of the field clock, multiplied by omega.
        section = -Q(5, 48) - mixed * ratio + clock_self * ratio**2
        self.assertEqual(section, Q(-17303, 169632))
