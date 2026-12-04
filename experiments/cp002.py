"""Reproduce EXP-002 with Python 3.11+ and the standard library. SPDX-License-Identifier: MIT."""

from collections.abc import Callable
from itertools import combinations, combinations_with_replacement
import json
from math import exp, isclose, sqrt, ulp
import platform

Points = tuple[complex, ...]
Field = Callable[[Points], Points]
ROOT3 = sqrt(3)
K = 1 / (1 + ROOT3)
TRIANGLE = (1 + 0j, complex(-0.5, ROOT3 / 2), complex(-0.5, -ROOT3 / 2))
SAMPLES = (0, 1, 2, 4, 8, 12)


def centroid(points: Points) -> complex:
    return sum(points) / len(points)


def cross(u: complex, v: complex) -> float:
    return (u.conjugate() * v).imag


def hull_width(points: Points) -> float:
    ordered = sorted(set(points), key=lambda z: (z.real, z.imag))

    def chain(vertices: list[complex]) -> list[complex]:
        boundary: list[complex] = []
        for vertex in vertices:
            while len(boundary) >= 2 and cross(
                boundary[-1] - boundary[-2], vertex - boundary[-1]
            ) <= 0:
                boundary.pop()
            boundary.append(vertex)
        return boundary

    if len(ordered) <= 1:
        return 0.0
    hull = chain(ordered)[:-1] + chain(ordered[::-1])[:-1]
    return sum(abs(vertex - hull[i - 1]) for i, vertex in enumerate(hull)) / 2


def statistics(points: Points) -> tuple[float, float, float]:
    mean = centroid(points)
    inertia = sum(abs(z - mean) ** 2 for z in points)
    distance_sum = sum(abs(x - y) for x, y in combinations(points, 2))
    return inertia, hull_width(points), distance_sum


def rk4_step(points: Points, field: Field, dt: float) -> Points:
    def advance(v: Points, step: float) -> Points:
        return tuple(x + step * dx for x, dx in zip(points, v, strict=True))

    k1 = field(points)
    k2 = field(advance(k1, dt / 2))
    k3 = field(advance(k2, dt / 2))
    k4 = field(advance(k3, dt))
    velocity = tuple((a + 2*b + 2*c + d) / 6 for a, b, c, d in zip(k1, k2, k3, k4))
    return advance(velocity, dt)


def sampled_flow(points: Points, field: Field, steps_per_unit: int) -> list[Points]:
    samples = [points]
    for step in range(1, SAMPLES[-1] * steps_per_unit + 1):
        points = rk4_step(points, field, 1 / steps_per_unit)
        if step % steps_per_unit == 0 and step // steps_per_unit in SAMPLES:
            samples.append(points)
    return samples


def consensus_field(points: Points) -> Points:
    return tuple(
        sum(exp(-abs(y - x)**2 / 25) * (y - x) for y in points) / len(points)
        for x in points
    )


def triangle_field(points: Points) -> Points:
    # Check the open CCW triangle chamber at every RK4 stage.
    outer = points[:3]
    mean = centroid(points)
    velocity = []
    for i, x in enumerate(outer):
        following = outer[(i + 1) % 3]
        assert cross(following - x, points[3] - x) > 0
        left = x - outer[i - 1]
        right = x - following
        velocity.append(mean - x + (left / abs(left) + right / abs(right)) / 2)
    return (*velocity, mean - points[3])


def coordinates(points: Points) -> list[list[float]]:
    return [[z.real, z.imag] for z in points]


def replay_consensus() -> list[dict[str, object]]:
    printed = (6.0, 3.127840937, 1.267470320, 0.174651137, 0.003199956, 0.000058609)
    start = (0j, 3 + 0j, 4j)
    coarse = sampled_flow(start, consensus_field, 256)
    fine = sampled_flow(start, consensus_field, 512)
    rows = []
    for time, points, earlier, reference in zip(SAMPLES, fine, coarse, printed, strict=True):
        width = hull_width(points)
        bound = 6 * exp(-exp(-1) * time)
        assert abs(width - reference) < 5e-10 and width <= bound + 1e-13
        assert abs(centroid(points) - centroid(start)) < 1e-12
        rows.append(dict(time=time, points=coordinates(points), width=width, bound=bound,
                         step_halving=abs(width - hull_width(earlier))))
    return rows


def collective_flow() -> list[dict[str, object]]:
    start = (0.99 + 0.03j, -0.40 + 0.80j, -0.46 - 0.71j, 0.16 - 0.06j)
    coarse = sampled_flow(start, triangle_field, 32)
    fine = sampled_flow(start, triangle_field, 64)
    rows = []
    last_gap = float("inf")
    for time, points, earlier in zip(SAMPLES, fine, coarse, strict=True):
        inertia, width, _ = statistics(points)
        offset = abs(points[3] - centroid(points[:3]))
        edge_errors = [abs(x - y) - 1.5 for x, y in combinations(points[:3], 2)]
        gap = sum(e**2 for e in edge_errors) / 6 + 3 * offset**2 / 8
        # Direct energy subtraction loses precision on the scale of the terms being canceled.
        roundoff = 32 * ulp(max(inertia / 2, width, 9 / 8))
        assert abs(gap - (inertia / 2 - width + 9 / 8)) <= roundoff
        assert gap < last_gap
        assert abs((points[3] - centroid(start)) - (start[3] - centroid(start))*exp(-time)) < 1e-9
        last_gap = gap
        rows.append(dict(time=time, points=coordinates(points), energy_gap=gap,
                         max_edge_error=max(map(abs, edge_errors)), center_offset=offset,
                         step_halving=max(abs(x-y) for x, y in zip(points, earlier))))
    assert last_gap < 1e-7
    return rows


def cubic_witness() -> list[dict[str, float]]:
    rows = []
    prediction = 72 - 48 * ROOT3
    symmetric_ratios = []
    for magnitude in (0.04, 0.02, 0.01, 0.005, 0.0025, 0.00125):
        scaled = []
        for sign in (-1, 1):
            step = sign * magnitude
            shear = -4 * K * step
            outer = tuple(z + step + shear * z.conjugate() for z in TRIANGLE)
            inertia, width, distance_sum = statistics((*outer, complex(-3 * step)))
            pair_gap = inertia / 2 - K * distance_sum + 1.5
            collective_gap = inertia / 2 - 2 / ROOT3 * width + 1.5
            assert pair_gap * step < 0 and collective_gap > 0
            scaled.append(pair_gap / step**3)
            rows.append(dict(step=step, pair_gap=pair_gap, collective_gap=collective_gap,
                             cubic_ratio=scaled[-1]))
        # Symmetric averaging cancels the fourth-order contamination in the ratio.
        symmetric_ratios.append(sum(scaled) / 2)
    # The leading truncation error after averaging is quadratic in the step.
    # Each halving should more than halve that error over the sampled steps.
    errors = [abs(ratio - prediction) for ratio in symmetric_ratios]
    assert all(fine < coarse / 2 for coarse, fine in zip(errors, errors[1:]))
    extrapolated = (4 * symmetric_ratios[-1] - symmetric_ratios[-2]) / 3
    assert isclose(extrapolated, prediction, rel_tol=1e-6)
    return rows


def lattice_check() -> dict[str, object]:
    grid = [complex(x, y) for x in range(-2, 3) for y in range(-2, 3)]
    low = sqrt(2 / 3)
    high = K * (1 + sqrt(2))
    crossing = (ROOT3 / 2 - low) / (high - low)
    count = 0
    max_ratio = 0.0
    best_score = 0.0
    best_shape: Points = ()
    for points in combinations_with_replacement(grid, 4):
        inertia, width, distance_sum = statistics(points)
        if inertia == 0:
            continue
        count += 1
        norm = sqrt(inertia)
        max_ratio = max(max_ratio, width / norm)
        reward = (1 - crossing) * 2 / ROOT3 * width + crossing * K * distance_sum
        if reward / norm > best_score:
            best_score = reward / norm
            best_shape = points
    assert count == 20450 and max_ratio <= 1.5 + 1e-14
    return dict(nonconstant_multisets=count, max_width_over_sqrt_inertia=max_ratio,
                t_star=crossing, best_scale_optimized_energy=-best_score**2 / 2,
                best_lattice_coordinates_before_scaling=coordinates(best_shape))


if __name__ == "__main__":
    results = dict(python=platform.python_version(), dataset_license="CC0-1.0",
                   consensus_rk4_steps_per_unit=[256, 512],
                   collective_rk4_steps_per_unit=[32, 64],
                   consensus=replay_consensus(), collective=collective_flow(),
                   cubic=cubic_witness(), lattice=lattice_check())
    print(json.dumps(results, indent=2, allow_nan=False))
