"""Regression checks for CP-002. SPDX-License-Identifier: MIT."""

from itertools import permutations
import json
from math import isclose, sqrt
from pathlib import Path
import subprocess
import sys
import unittest

from experiments import cp002 as model

ROOT = Path(__file__).resolve().parents[1]


class GeometryTests(unittest.TestCase):
    def test_hull_boundaries_and_invariances(self) -> None:
        cases = [
            ((0j,) * 4, 0),
            ((0j, 1 + 0j, 1 + 0j, 3 + 0j), 3),
            ((0j, 3 + 0j, 4j, 0.2 + 0.2j), 6),
            ((0j, 3 + 0j, 4j, 1.5 + 2j), 6),
            ((0j, 1 + 0j, 1 + 1j, 1j), 2),
        ]
        for points, width in cases:
            for order in permutations(points):
                transformed = tuple(2j * p.conjugate() + 3 - 4j for p in order)
                self.assertAlmostEqual(model.hull_width(transformed), 2 * width)

    def test_gradient_in_triangle_chamber(self) -> None:
        points = (1 + 0.1j, -0.45 + 0.95j, -0.5 - 0.8j, 0.08j)
        velocity = model.triangle_field(points)

        def energy(positions: model.Points) -> float:
            inertia, width, _ = model.statistics(positions)
            return inertia / 2 - width

        for i in range(4):
            for direction in (1, 1j):
                delta = 1e-5 * direction
                plus = list(points)
                minus = list(points)
                plus[i] += delta
                minus[i] -= delta
                derivative = (energy(tuple(plus)) - energy(tuple(minus))) / 2e-5
                self.assertAlmostEqual(derivative, -(direction.conjugate()*velocity[i]).real,
                                       delta=1e-9)
        self.assertAlmostEqual(abs(sum(velocity)), 0)

    def test_sharp_constant_and_rhombus_energy(self) -> None:
        points = (*model.TRIANGLE, 0j)
        inertia, width, _ = model.statistics(points)
        self.assertAlmostEqual(width / sqrt(inertia), 1.5)
        for p, q in [(0.6, 0.8), (sqrt(0.5), sqrt(0.5))]:
            rhombus = (complex(p), 1j*q, complex(-p), -1j*q)
            inertia, width, _ = model.statistics(rhombus)
            self.assertAlmostEqual(inertia / 2 - width, -1)

    def test_saved_experiment_replays(self) -> None:
        output = subprocess.check_output(
            [sys.executable, "-I", str(ROOT / "experiments/cp002.py")], text=True
        )
        observed = json.loads(output)
        recorded = json.loads((ROOT / "data/EXP-002.json").read_text())
        for key in ("dataset_license", "consensus_rk4_steps_per_unit",
                    "collective_rk4_steps_per_unit"):
            self.assertEqual(observed[key], recorded[key])
        for section in ("consensus", "collective", "cubic"):
            for current, saved in zip(observed[section], recorded[section], strict=True):
                self.assertEqual(current.keys(), saved.keys())
                for key, value in current.items():
                    if key == "points":
                        for a, b in zip(value, saved[key], strict=True):
                            self.assertLess(abs(complex(*a) - complex(*b)), 1e-11)
                    else:
                        # Dividing an energy difference by step cubed amplifies rounding.
                        tolerance = 2e-6 if key == "cubic_ratio" else 2e-12
                        self.assertTrue(isclose(value, saved[key], abs_tol=tolerance, rel_tol=0),
                                        (section, key, value, saved[key]))
        for key in ("nonconstant_multisets", "max_width_over_sqrt_inertia",
                    "t_star", "best_scale_optimized_energy"):
            self.assertAlmostEqual(observed["lattice"][key], recorded["lattice"][key], places=12)
        # Rotations and translations give tied witnesses, so verify each by its score.
        for run in (observed, recorded):
            lattice = run["lattice"]
            points = tuple(complex(*xy) for xy in lattice["best_lattice_coordinates_before_scaling"])
            self.assertEqual(len(points), 4)
            self.assertTrue(all(coord in range(-2, 3) for z in points for coord in (z.real, z.imag)))
            inertia, width, total = model.statistics(points)
            t = lattice["t_star"]
            reward = (1 - t) * 2 * width / sqrt(3) + t * model.K * total
            self.assertAlmostEqual(-reward**2 / (2 * inertia), lattice["best_scale_optimized_energy"])
