"""EXP-003 coordinate, shooting, and Floquet replay checks (SPDX-License-Identifier: MIT)."""

from itertools import combinations
import json
from math import pi, sqrt
from pathlib import Path
import unittest

from experiments import cp002, cp006


class StandingWaveDetuning(unittest.TestCase):
    def test_triplet_invariance_under_full_physical_hessian(self) -> None:
        def physical_forces(points: cp002.Points, fields: cp002.Points) -> cp002.Points:
            center = cp002.centroid(points)
            unit_descent = cp002.triangle_field(points)
            spatial = []
            internal = []
            for i, point in enumerate(points):
                attraction = center - point
                width_force = unit_descent[i] - attraction
                spatial.append(attraction + (2 / sqrt(3)) * width_force - sum(
                    (point - other) * abs(fields[i] - fields[j])**2
                    for j, other in enumerate(points)
                ))
                internal.append(-sum(
                    (1 + abs(point - other)**2) * (fields[i] - fields[j])
                    for j, other in enumerate(points)
                ))
            return (*spatial, *internal)

        radius, step = 0.79, 1e-5
        points = tuple(radius * site for site in cp006.REFERENCE)
        bases = ((cp006.BASIS, cp006.PROJECTED), (cp006.AUXILIARY_BASIS, cp006.AUXILIARY))
        for field in (-0.13, 0.0, 0.13):
            fields = tuple(complex(field * value) for value in cp006.COLLECTIVE)
            for basis, coefficients in bases:
                stiffness = cp006.stiffness(radius, field, coefficients)
                embedded = [(*spatial, *internal) for spatial, internal in basis]
                for col, (spatial, internal) in enumerate(basis):
                    forces = [
                        physical_forces(tuple(x + h * v for x, v in zip(points, spatial, strict=True)),
                                        tuple(u + h * w for u, w in zip(fields, internal, strict=True)))
                        for h in (-step, step)
                    ]
                    # Forces are minus the potential gradient. Compare in all eight
                    # complex physical coordinates, including components outside the block.
                    with self.subTest(field=field, auxiliary=basis is cp006.AUXILIARY_BASIS, column=col):
                        for site, (minus, plus) in enumerate(zip(*forces, strict=True)):
                            expected = sum(stiffness[row][col] * vector[site]
                                           for row, vector in enumerate(embedded))
                            self.assertLess(abs((minus - plus) / (2 * step) - expected), 5e-9)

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
        tolerances = dict(shear=3e-7, breathing=3e-7, centroid_shift=6e-5,
                          parallel_field=6e-5, perpendicular_field=5e-7)
        for name, target in cp006.HALF_PHASE_PREDICTIONS.items():
            with self.subTest(branch=name):
                fine_coeff = [row["half_detuning_coefficients"][name] for row in fine]
                coarse_coeff = [row["half_detuning_coefficients"][name] for row in replay[::2]]
                fine_errors = [abs(value - target) for value in fine_coeff]
                coarse_errors = [abs(value - target) for value in coarse_coeff]
                # With fourth-order RK4 and halved steps, 16/15 of the grid
                # difference estimates the coarse integration error. Dividing
                # phases by A² amplifies this error at the smallest amplitude.
                grid_errors = [16 / 15 * abs(c - f) for c, f in zip(coarse_coeff, fine_coeff, strict=True)]
                for i in range(1, len(fine)):
                    self.assertLess(fine_errors[i], fine_errors[i - 1] / 3)
                    coarse_bound = coarse_errors[i - 1] / 3
                    endpoints = (i - 1, i)
                    if any(coarse_errors[j] <= 2 * grid_errors[j] for j in endpoints):
                        # Near the discretization error, cancellation can make a
                        # raw coarse ratio spuriously small. Budget both endpoints.
                        coarse_bound += grid_errors[i] + grid_errors[i - 1] / 3
                    self.assertLess(coarse_errors[i], coarse_bound)
                self.assertAlmostEqual((4 * fine_coeff[-1] - fine_coeff[-2]) / 3, target,
                                       delta=tolerances[name])
