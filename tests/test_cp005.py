"""Independent coordinate and spectral checks for CP-005 (SPDX-License-Identifier: MIT)."""

import unittest
from itertools import combinations
from math import atan2, cos, log2, pi, sin, sqrt

from experiments import cp002 as model


def eigenvalues(matrix: list[list[float]]) -> list[float]:
    """Diagonalize a small real symmetric matrix by Jacobi rotations."""
    work = [row.copy() for row in matrix]
    n = len(work)
    pairs = list(combinations(range(n), 2))
    for _ in range(100 * n):
        p, q = max(pairs, key=lambda pair: abs(work[pair[0]][pair[1]]))
        off = work[p][q]
        if abs(off) < 1e-14:
            return sorted(work[i][i] for i in range(n))
        dp, dq = work[p][p], work[q][q]
        angle = atan2(2 * off, dq - dp) / 2
        c, s = cos(angle), sin(angle)
        for k in range(n):
            if k in (p, q):
                continue
            a, b = work[k][p], work[k][q]
            work[k][p] = work[p][k] = c * a - s * b
            work[k][q] = work[q][k] = s * a + c * b
        work[p][p] = c * c * dp - 2 * c * s * off + s * s * dq
        work[q][q] = s * s * dp + 2 * c * s * off + c * c * dq
        work[p][q] = work[q][p] = 0.0
    raise AssertionError("Jacobi rotations did not converge")


def graph_spectrum(points: tuple[complex, ...]) -> list[float]:
    matrix = [[0.0] * len(points) for _ in points]
    for i, j in combinations(range(len(points)), 2):
        weight = 1 + abs(points[i] - points[j]) ** 2
        matrix[i][i] += weight
        matrix[j][j] += weight
        matrix[i][j] = matrix[j][i] = -weight
    return eigenvalues(matrix)


class ResearchChecks(unittest.TestCase):
    def test_kite_hessian_in_physical_coordinates(self) -> None:
        rho = (3 - 2 * sqrt(2)) * (2 + sqrt(3))
        side = 1 / (sqrt(3) + rho)
        diagonal = rho * side
        eta = 0.60247009806405783937  # Isolated by the CP-004 rational certificate.
        length = 2 / (2 - eta)
        fraction = (1 - sqrt(2 / eta) * (1 - eta)) / 2
        sites = (-1 + 0j, 1 + 0j, 1j * (1 - fraction) * length, -1j * fraction * length)
        inertia, width, distance_sum = model.statistics(sites)
        scale = (2 * (side - diagonal) * width + diagonal * distance_sum) / inertia
        points = tuple(scale * (z - model.centroid(sites)) for z in sites)
        # Ordinary physical coordinates include two translation null directions.
        matrix = [
            [float(i == j) - (0.25 if i % 2 == j % 2 else 0.0) for j in range(8)]
            for i in range(8)
        ]
        gradient = list(points)
        for i, j in combinations(range(4), 2):
            delta = points[i] - points[j]
            unit = delta / abs(delta)
            weight = diagonal if (i, j) in ((0, 1), (2, 3)) else side
            gradient[i] -= weight * unit
            gradient[j] += weight * unit
            normal = (-unit.imag, unit.real)
            for m, sign_m in ((i, 1), (j, -1)):
                for n, sign_n in ((i, 1), (j, -1)):
                    for a in range(2):
                        for b in range(2):
                            matrix[2*m+a][2*n+b] -= (
                                sign_m * sign_n * weight * normal[a] * normal[b] / abs(delta)
                            )
        self.assertLess(max(map(abs, gradient)), 2e-14)
        expected = [-0.3078757674, 0, 0, 0, 0.4628235301, 0.5315199163, 0.7693578315, 1]
        for actual, target in zip(eigenvalues(matrix), expected, strict=True):
            self.assertAlmostEqual(actual, target, delta=1e-9)

    def test_finite_tensor_geometry(self) -> None:
        # Pin the exact star witness using integer distances scaled by three.
        weights = (0, 1, 1, 1)
        witness = (-3, 1, 1, 1)
        value = sum(
            2 * witness[i] * witness[j] * (weights[i] + weights[j]) ** 2
            for i, j in combinations(range(4), 2)
        )
        self.assertEqual(value, 6)
        leaf = 1 / (2 + 2 / sqrt(3))
        interior = (2 / sqrt(3) - 1) * leaf
        weights_real = (leaf, leaf, leaf, interior)
        points = tuple((leaf + interior) * n for n in model.TRIANGLE) + (0j,)
        for k in (2, 3, 4):
            for indices in combinations(range(4), k):
                width = model.hull_width(tuple(points[i] for i in indices))
                price = sum(weights_real[i] for i in indices)
                self.assertAlmostEqual(price - width, interior if k == 4 else 0)

    def test_dimension_and_negative_direction_from_wire_prices(self) -> None:
        for weights, positive, negative in (
            ((1, 1), 1, 0), ((1, 2, 3), 2, 0), ((1, 1, 1, 1), 3, 0),
            ((2 / sqrt(3) - 1, 1, 1, 1), 2, 0), ((0.05, 1, 1, 1), 2, 1),
            ((0, 0, 0, 0), 0, 0), ((0, 0, 1, 2), 1, 0), ((0, 1, 1, 1), 2, 1),
            ((1, 1, 1, 1, 1), 4, 0), ((0.01, 1, 1, 1, 1), 3, 1),
        ):
            with self.subTest(weights=weights):
                n = len(weights)
                squared = [
                    [0.0 if i == j else (a + b)**2 for j, b in enumerate(weights)]
                    for i, a in enumerate(weights)
                ]
                means = [sum(row) / n for row in squared]
                grand_mean = sum(means) / n
                gram = [
                    [(means[i] + means[j] - grand_mean - val) / 2 for j, val in enumerate(row)]
                    for i, row in enumerate(squared)
                ]
                spectrum = eigenvalues(gram)
                self.assertEqual(sum(value > 1e-10 for value in spectrum), positive)
                self.assertEqual(sum(value < -1e-10 for value in spectrum), negative)
                if min(weights) > 0:
                    curvatures = [1 / weight for weight in weights]
                    criterion = sum(curvatures)**2 - (n - 2) * sum(k*k for k in curvatures)
                    self.assertEqual(criterion < -1e-9, negative == 1)
                if weights == (0, 1, 1, 1):
                    for actual, target in zip(spectrum, (-0.25, 0, 2, 2), strict=True):
                        self.assertAlmostEqual(actual, target)

    def test_circulating_wave_in_full_site_equations(self) -> None:
        def derivative(state: model.Points) -> model.Points:
            points, fields = state[:4], state[4:8]
            velocities = state[8:]
            # The existing chamber routine uses unit width reward; calibrate it to E_W.
            center = model.centroid(points)
            unit_descent = model.triangle_field(points)
            forces = []
            wave_forces = []
            for i, point in enumerate(points):
                attraction = center - point
                width_force = unit_descent[i] - attraction
                forces.append(attraction + (2 / sqrt(3)) * width_force - sum(
                    (point - other) * abs(fields[i] - fields[j])**2
                    for j, other in enumerate(points)
                ))
                wave_forces.append(-sum(
                    (1 + abs(point - other)**2) * (fields[i] - fields[j])
                    for j, other in enumerate(points)
                ))
            return (*velocities, *forces, *wave_forces)

        points = tuple(n / 2 for n in model.TRIANGLE) + (0j,)
        fields = (0.25 + 0j, 0.25 + 0j, 0.25 + 0j, -0.75 + 0j)
        frequency = sqrt(5)
        state: model.Points = (*points, *fields, *(0j for _ in points),
                               *(1j * frequency * u for u in fields))
        steps = 128
        for quarter in range(1, 5):
            for _ in range(steps):
                state = model.rk4_step(state, derivative, pi / (2 * frequency * steps))
            phase = (1j)**quarter
            expected = (*points, *(phase*u for u in fields), *(0j for _ in points),
                        *(1j * frequency * phase * u for u in fields))
            self.assertLess(max(abs(x - y) for x, y in zip(state, expected, strict=True)), 1e-8)

    def test_amended_energy_curvature(self) -> None:
        # Evaluate the lowest centered eigenvalue from all six perturbed edges.
        shift = 0.21 + 0.13j
        shear = 0.43 - 0.32j
        dilation, rotation = -0.12, 0.17
        for r in (0.2, 0.5, 0.9):
            with self.subTest(radius=r):
                points = tuple(r * n for n in model.TRIANGLE) + (0j,)
                amplitude_squared = 3 * (1 - r) / (4 * r)
                spin = 2 * sqrt(1 + r**2) * amplitude_squared
                modes = [0, 4 + 4*r*r, 4 + 10*r*r, 4 + 10*r*r]
                for actual, target in zip(graph_spectrum(points), modes, strict=True):
                    self.assertAlmostEqual(actual, target)
                direction = tuple(
                    shift + r * ((dilation + rotation * 1j) * n + shear * n.conjugate())
                    for n in model.TRIANGLE
                ) + (-3 * shift,)

                def energy(step: float) -> float:
                    perturbed = tuple(x + step*v for x, v in zip(points, direction, strict=True))
                    inertia, width, _ = model.statistics(perturbed)
                    return inertia/2 - (2/sqrt(3))*width + spin*sqrt(graph_spectrum(perturbed)[1])

                step = 1e-4
                plus, zero, minus = energy(step), energy(0), energy(-step)
                self.assertLess(abs((plus - minus) / (2*step)), 2e-6)
                # In the manuscript's coordinates H is the conjugate of shear.
                predicted = (
                    3*r*(1+r**3)/(1+r*r) * dilation**2
                    + (32/r-20) * abs(shift)**2
                    - 8*(1-r) * (shift*shear).real
                    + r*(r+0.5) * abs(shear)**2
                )
                self.assertAlmostEqual((plus - 2*zero + minus) / step**2, predicted, delta=2e-5)

    def test_standing_wave_and_polarization(self) -> None:
        # Position and velocity are the real and imaginary parts of each component.
        def derivative(state: model.Points) -> model.Points:
            radius, field, transverse = state
            stiffness = 4 * (1 + radius.real**2)
            return (
                complex(radius.imag, 1 - radius.real - 4 * radius.real * field.real**2 / 3),
                complex(field.imag, -stiffness * field.real),
                complex(transverse.imag, -stiffness * transverse.real),
            )

        errors = []
        for amplitude in (0.1, 0.05, 0.025):
            with self.subTest(amplitude=amplitude):
                epsilon = amplitude**2
                initial_radius = 1 - (20 / 31) * epsilon
                frequency = sqrt(8) * (1 - (61 / 186) * epsilon)
                state: model.Points = (complex(initial_radius), complex(amplitude), 1j * frequency)
                steps = 256
                dt = pi / (2 * frequency * steps)
                for _ in range(steps):
                    state = model.rk4_step(state, derivative, dt)
                radius, field, _ = state
                # Truncating the analytic shooting data gives residuals of orders 4 and 5.
                self.assertLess(abs(radius.imag), 2*amplitude**4)
                self.assertLess(abs(field.real), 2*amplitude**5)
                self.assertAlmostEqual(initial_radius - radius.real, (4/93)*epsilon,
                                       delta=epsilon**2)
                # Phase-normalized perpendicular field with Y(0)=0 and Y'(0)=1.
                for _ in range(3 * steps):
                    state = model.rk4_step(state, derivative, dt)
                transverse = state[2]
                self.assertAlmostEqual(transverse.real, -2 * pi * epsilon / 93,
                                       delta=4 * epsilon**2)
                errors.append((abs(radius.imag), abs(field.real),
                               abs(initial_radius - radius.real - 4 * epsilon / 93),
                               abs(transverse.real + 2 * pi * epsilon / 93)))
        # Halving A should reduce quartic errors by about 16 and quintic errors by 32.
        for coarse, fine in zip(errors, errors[1:]):
            for before, after, order in zip(coarse, fine, (4, 5, 4, 4), strict=True):
                self.assertGreater(log2(before / after), order - 0.25)
