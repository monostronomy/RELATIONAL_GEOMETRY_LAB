"""EXP-003 coordinate, shooting, and Floquet replay checks (SPDX-License-Identifier: MIT)."""

from itertools import combinations
import json
from math import pi, sqrt
from pathlib import Path
import unittest

from experiments import cp002, cp006


class StandingWaveDetuning(unittest.TestCase):
    def test_edge_hessian_against_energy(self) -> None:
        radius, field = 0.79, 0.13
        bases = ((cp006.BASIS, cp006.PROJECTED), (cp006.AUXILIARY_BASIS, cp006.AUXILIARY))
        for basis, coefficients in bases:
            matrix = cp006.stiffness(radius, field, coefficients)
            for direction in ((1, 0, 1), (0, 1, -1), (0.6, -0.4, 0.7)):
                def potential(step: float) -> float:
                    sites = tuple(
                        radius * n + step * sum(v * base[0][i]
                                                for v, base in zip(direction, basis, strict=True))
                        for i, n in enumerate(cp006.REFERENCE)
                    )
                    wave = tuple(
                        field * e + step * sum(v * base[1][i]
                                               for v, base in zip(direction, basis, strict=True))
                        for i, e in enumerate(cp006.COLLECTIVE)
                    )
                    inertia, width, _ = cp002.statistics(sites)
                    elastic = sum((1 + abs(sites[i] - sites[j])**2) * abs(wave[i] - wave[j])**2
                                  for i, j in combinations(range(4), 2))
                    return inertia / 2 - 2 * width / sqrt(3) + elastic / 2

                step = 1e-4
                observed = (potential(step) - 2 * potential(0) + potential(-step)) / step**2
                expected = sum(direction[i] * matrix[i][j] * direction[j]
                               for i in range(3) for j in range(3))
                with self.subTest(auxiliary=basis is cp006.AUXILIARY_BASIS, direction=direction):
                    self.assertAlmostEqual(observed, expected, delta=3e-7)

    def test_reproduce_periodic_orbit_and_five_phases(self) -> None:
        path = Path(__file__).resolve().parents[1] / "data" / "EXP-003.json"
        saved = json.loads(path.read_text(encoding="utf-8"))["measurements"]
        replay = cp006.experiment()["measurements"]
        for observed, recorded in zip(replay, saved, strict=True):
            with self.subTest(amplitude=observed["amplitude"], steps=observed["steps_per_quarter"]):
                self.assertEqual(observed["amplitude"], recorded["amplitude"])
                self.assertEqual(observed["steps_per_quarter"], recorded["steps_per_quarter"])
                self.assertAlmostEqual(observed["initial_radius"], recorded["initial_radius"],
                                       delta=2e-12)
                self.assertAlmostEqual(observed["period"], recorded["period"], delta=2e-12)
                for key in ("monodromy", "auxiliary_monodromy"):
                    for row, reference in zip(observed[key], recorded[key], strict=True):
                        for entry, target in zip(row, reference, strict=True):
                            self.assertAlmostEqual(entry, target, delta=2e-10)
                for name in cp006.HALF_PHASE_LIMITS:
                    self.assertAlmostEqual(observed["half_phase_turns"][name],
                                           recorded["half_phase_turns"][name], delta=3e-12)
                    self.assertAlmostEqual(observed["half_detuning_coefficients"][name],
                                           recorded["half_detuning_coefficients"][name], delta=3e-8)
                self.assertAlmostEqual(observed["shear_phase_turns"], recorded["shear_phase_turns"],
                                       delta=3e-12)
                self.assertLess(observed["quarter_residual"], cp006.SHOOT_TOLERANCE)
                self.assertLess(observed["full_period_closure"], 2e-11)
                self.assertLess(observed["symplectic_defect"], 2e-10)
                self.assertLess(observed["auxiliary_symplectic_defect"], 2e-10)
                self.assertAlmostEqual(observed["time_energy_reciprocal_sum"], 2, delta=5e-11)

        fine = replay[1::2]
        errors = []
        for coarse, row in zip(replay[::2], fine, strict=True):
            a = row["amplitude"]
            with self.subTest(amplitude=a):
                self.assertGreater(row["shear_phase_turns"], 0.25)
                self.assertLess(abs(row["shear_phase_turns"] - coarse["shear_phase_turns"]), 5e-11)
                self.assertLess(abs(row["period"] - coarse["period"]), 6e-10)
                self.assertLess(row["full_period_closure"], coarse["full_period_closure"] / 10)
                self.assertLess(row["symplectic_defect"], coarse["symplectic_defect"] / 10)
                self.assertLess(row["auxiliary_symplectic_defect"],
                                coarse["auxiliary_symplectic_defect"] / 10)
                for name in cp006.HALF_PHASE_LIMITS:
                    self.assertAlmostEqual(row["half_phase_turns"][name], coarse["half_phase_turns"][name],
                                           delta=3e-10)
            errors.append((
                abs((1 - row["initial_radius"]) / a**2 - 20 / 31),
                abs((row["period"] / (2*pi / sqrt(8)) - 1) / a**2 - 61 / 186),
                abs(row["detuning_coefficient"] - cp006.PREDICTION),
            ))
        # All three amplitude-normalized corrections approach their limiting values quadratically.
        for larger, smaller in zip(errors, errors[1:]):
            for before, after in zip(larger, smaller, strict=True):
                self.assertLess(after, before / 3.5)
        extrapolated = (4*fine[-1]["detuning_coefficient"] - fine[-2]["detuning_coefficient"]) / 3
        self.assertAlmostEqual(extrapolated, 1555/42408, delta=3e-7)

        # The centroid and parallel-field phases have larger fourth-order shifts.
        # Check improvement on each grid, then extrapolate the finer-grid coefficients.
        tolerances = dict(shear=3e-7, breathing=3e-7, centroid_shift=6e-5,
                          parallel_field=6e-5, perpendicular_field=5e-7)
        for name, target in cp006.HALF_PHASE_PREDICTIONS.items():
            with self.subTest(branch=name):
                for grid in (replay[::2], fine):
                    branch_errors = [abs(row["half_detuning_coefficients"][name] - target) for row in grid]
                    for current, next_error in zip(branch_errors, branch_errors[1:]):
                        self.assertLess(next_error, current / 3)
                coefficients = [row["half_detuning_coefficients"][name] for row in fine[-2:]]
                self.assertAlmostEqual((4 * coefficients[1] - coefficients[0]) / 3, target,
                                       delta=tolerances[name])
