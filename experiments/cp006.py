"""Run EXP-003 with python3 -m experiments.cp006 (Python 3.11+, SPDX-License-Identifier: MIT)."""

from itertools import combinations
import json
from math import acos, pi, sqrt
import platform

from .cp002 import Points, ROOT3, TRIANGLE, rk4_step


AMPLITUDES = (0.08, 0.04, 0.02, 0.01)
QUARTER_STEPS = (128, 256)
PREDICTION = 1555 / 42408
HALF_PHASE_LIMITS = dict(shear=1 / 8, breathing=sqrt(2) / 8, centroid_shift=sqrt(2) / 8,
                         parallel_field=sqrt(7) / 4 - 0.5, perpendicular_field=sqrt(7) / 4 - 0.5)
HALF_PHASE_PREDICTIONS = dict(shear=PREDICTION / 2, breathing=91 * sqrt(2) / 1488,
                              centroid_shift=4643 * sqrt(2) / 10416,
                              parallel_field=-48077 * sqrt(7) / 296856,
                              perpendicular_field=-193 * sqrt(7) / 5208)
TRIPLE_BRACKETS = dict(shear=(-0.25, 0.25), centroid_shift=(-1.6, -1.07),
                       parallel_field=(-1.07, -0.62))
SHOOT_TOLERANCE = 2e-14
REFERENCE = (*TRIANGLE, 0j)
COLLECTIVE = tuple(value / sqrt(12) for value in (1, 1, 1, -3))
ZERO = (0j,) * 4
# Each entry is a centered spatial basis vector and a scalar internal basis vector.
BASIS = (
    (tuple(value.conjugate() / ROOT3 for value in REFERENCE), ZERO),
    (tuple(complex(value) for value in COLLECTIVE), ZERO),
    (ZERO, tuple(sqrt(2 / 3) * value.real for value in REFERENCE)),
)
AUXILIARY_BASIS = (
    (tuple(value / ROOT3 for value in REFERENCE), ZERO),
    (ZERO, tuple(complex(value) for value in COLLECTIVE)),
    (ZERO, tuple(1j * sqrt(2 / 3) * value.real for value in REFERENCE)),
)


def dot(left: complex, right: complex) -> float:
    return (left.conjugate() * right).real


def projected_coefficients(basis=BASIS):
    """Contract the physical Hessian of the energy edge by edge onto unit-mass coordinates."""
    coefficients = []
    for spatial_a, internal_a in basis:
        row = []
        for spatial_b, internal_b in basis:
            constant = sum(dot(u, v) for u, v in zip(spatial_a, spatial_b, strict=True))
            width = field_squared = mixed = radius_squared = 0.0
            for i, j in combinations(range(4), 2):
                edge = REFERENCE[i] - REFERENCE[j]
                direction = edge / abs(edge)
                da, db = spatial_a[i] - spatial_a[j], spatial_b[i] - spatial_b[j]
                ua, ub = internal_a[i] - internal_a[j], internal_b[i] - internal_b[j]
                mode_difference = COLLECTIVE[i] - COLLECTIVE[j]
                if j < 3:  # Only the three outer edges contribute to the hull perimeter.
                    normal = 1j * direction
                    width -= dot(normal, da) * dot(normal, db) / (ROOT3 * abs(edge))
                field_squared += mode_difference**2 * dot(da, db)
                mixed += 2 * mode_difference * (dot(edge, da) * ub.real + dot(edge, db) * ua.real)
                constant += dot(ua, ub)
                radius_squared += abs(edge)**2 * dot(ua, ub)
            row.append((constant, width, field_squared, mixed, radius_squared))
        coefficients.append(row)
    return coefficients


PROJECTED = projected_coefficients()
AUXILIARY = projected_coefficients(AUXILIARY_BASIS)


def stiffness(radius: float, field: float, coefficients=PROJECTED) -> list[list[float]]:
    return [
        [base + width / radius + ff * field**2 + rf * radius * field + rr * radius**2
         for base, width, ff, rf, rr in row]
        for row in coefficients
    ]


def background(radius: complex, normalized_field: complex, amplitude: float) -> Points:
    r, h = radius.real, normalized_field.real
    return (
        complex(radius.imag, 1 - r - (4 / 3) * r * (amplitude * h)**2),
        complex(normalized_field.imag, -4 * (1 + r*r) * h),
    )


def shoot(amplitude: float, steps: int) -> tuple[float, float, float]:
    """Solve for the initial radius and first quarter-period by Newton iteration."""
    def with_sensitivity(state: Points) -> Points:
        radius, wave, dr, dh = state
        r, h = radius.real, wave.real
        return (*background(radius, wave, amplitude),
                complex(dr.imag, -(1 + (4 / 3) * (amplitude*h)**2) * dr.real
                        - (8 / 3) * r * amplitude**2 * h * dh.real),
                complex(dh.imag, -8*r*h*dr.real - 4*(1 + r*r)*dh.real))

    start_radius, quarter = 1.0, pi / (2 * sqrt(8))
    for _ in range(8):
        # The last two components are derivatives with respect to initial radius.
        state = (complex(start_radius), 1+0j, 1+0j, 0j)
        for _ in range(steps):
            state = rk4_step(state, with_sensitivity, quarter / steps)
        radius, wave, dr, dh = state
        first, second = radius.imag, wave.real
        residual = max(abs(first), abs(second))
        if residual < SHOOT_TOLERANCE:
            return start_radius, quarter, residual
        acceleration = background(radius, wave, amplitude)[0].imag
        determinant = dr.imag * wave.imag - acceleration * dh.real
        start_radius -= (wave.imag * first - acceleration * second) / determinant
        quarter -= (dr.imag * second - dh.real * first) / determinant
    raise ArithmeticError("Quarter-period shooting did not converge")


def period_matrix(amplitude: float, radius: float, quarter: float, steps: int,
                  coefficients=PROJECTED):
    """Integrate the normalized wave and six independent linear variations over its full period."""
    def derivative(state: Points) -> Points:
        geometry, wave = state[:2]
        matrix = stiffness(geometry.real, amplitude * wave.real, coefficients)
        velocities = list(background(geometry, wave, amplitude))
        for start in range(2, len(state), 3):
            column = state[start:start + 3]
            for index, row in enumerate(matrix):
                accel = -sum(k * z.real for k, z in zip(row, column, strict=True))
                velocities.append(complex(column[index].imag, accel))
        return tuple(velocities)

    # The real part stores position, the imaginary part physical-time velocity.
    variations = tuple(complex(index == col, index + 3 == col)
                       for col in range(6) for index in range(3))
    state = (complex(radius), 1+0j, *variations)
    for _ in range(4 * steps):
        state = rk4_step(state, derivative, quarter / steps)
    closure = max(abs(state[0] - radius), abs(state[1] - 1))
    columns = []
    for start in range(2, len(state), 3):
        column = state[start:start + 3]
        columns.append([z.real for z in column] + [z.imag for z in column])
    return [list(row) for row in zip(*columns, strict=True)], closure


def symplectic_defect(matrix: list[list[float]]) -> float:
    defect = 0.0
    for i, j in combinations(range(6), 2):
        pairing = sum(matrix[k][i] * matrix[k+3][j] - matrix[k+3][i] * matrix[k][j]
                      for k in range(3))
        defect = max(defect, abs(pairing - (j == i + 3)))
    return defect


def triple_phases(matrix: list[list[float]]) -> dict[str, float]:
    """Positive full phases in turns modulo one for the reflection triple."""
    square = [[sum(matrix[i][k] * matrix[k][j] for k in range(6))
               for j in range(6)] for i in range(6)]
    trace = sum(matrix[i][i] for i in range(6))
    # Power sums of the three values x = lambda + 1/lambda for a symplectic matrix.
    power2 = sum(square[i][i] for i in range(6)) + 6
    power3 = sum(square[i][k] * matrix[k][i] for i in range(6) for k in range(6)) + 3*trace
    elementary2 = (trace**2 - power2) / 2
    elementary3 = (trace**3 - 3*trace*power2 + 2*power3) / 6

    def polynomial(x: float) -> float:
        return ((x - trace) * x + elementary2) * x - elementary3

    # Three disjoint open sign-changing intervals isolate every root of a cubic.
    phases = {}
    for branch, (lower, upper) in TRIPLE_BRACKETS.items():
        sign = polynomial(lower)
        if sign * polynomial(upper) >= 0:
            raise ArithmeticError(f"The {branch} reciprocal pair was not isolated")
        for _ in range(55):
            mid = (lower + upper) / 2
            if sign * polynomial(mid) > 0:
                lower = mid
            else:
                upper = mid
        phases[branch] = acos((lower + upper) / 4) / (2 * pi)
    return phases


def auxiliary_phases(matrix: list[list[float]]) -> tuple[float, float, float]:
    """Extract breathing and perpendicular phases and the time/energy neutral pair sum."""
    # The (breathing, collective field) block has two reciprocal pairs.
    radial = (0, 1, 3, 4)
    trace = sum(matrix[i][i] for i in radial)
    trace_square = sum(matrix[i][j] * matrix[j][i] for i in radial for j in radial)
    difference = sqrt(2 * (trace_square + 4) - trace**2)
    breathing, neutral = (trace - difference) / 2, (trace + difference) / 2
    perpendicular = matrix[2][2] + matrix[5][5]
    if not (-1.6 < breathing < -1.07 and 1.9 < neutral < 2.1 and -1.07 < perpendicular < -0.62):
        raise ArithmeticError("An auxiliary reciprocal pair left its isolation interval")
    return acos(breathing / 2) / (2*pi), acos(perpendicular / 2) / (2*pi), neutral


def measure(amplitude: float, steps: int) -> dict:
    radius, quarter, residual = shoot(amplitude, steps)
    matrix, closure = period_matrix(amplitude, radius, quarter, steps)
    auxiliary, _ = period_matrix(amplitude, radius, quarter, steps, AUXILIARY)
    full = triple_phases(matrix)
    full["breathing"], full["perpendicular_field"], neutral = auxiliary_phases(auxiliary)
    # At these amplitudes every spatial full phase is in (0, 1/2). The high
    # field exponent is in (1, 3/2): the sign compensation cancels the
    # extra half turn, giving the same principal-full-phase division by two.
    half = {name: full[name] / 2 for name in HALF_PHASE_LIMITS}
    detuning = {name: (phase - HALF_PHASE_LIMITS[name]) / amplitude**2
                for name, phase in half.items()}
    phase = full["shear"]
    return dict(amplitude=amplitude, steps_per_quarter=steps, initial_radius=radius,
                period=4*quarter, quarter_residual=residual, full_period_closure=closure,
                symplectic_defect=symplectic_defect(matrix), shear_phase_turns=phase,
                detuning_coefficient=(phase - 0.25) / amplitude**2, monodromy=matrix,
                half_phase_turns=half, half_detuning_coefficients=detuning,
                auxiliary_monodromy=auxiliary, auxiliary_symplectic_defect=symplectic_defect(auxiliary),
                time_energy_reciprocal_sum=neutral)


def experiment() -> dict:
    return dict(experiment="EXP-003", dataset_license="CC0-1.0",
                python=platform.python_version(), integrator="classical RK4",
                dependencies="Python standard library", command="python3 -m experiments.cp006",
                random_seed=None,
                shooting_seed=dict(initial_radius=1.0, quarter_period=pi/(2*sqrt(8))),
                shooting_tolerance=SHOOT_TOLERANCE, predicted_coefficient=PREDICTION,
                half_phase_limits=HALF_PHASE_LIMITS, predicted_half_coefficients=HALF_PHASE_PREDICTIONS,
                isolation=dict(variable="full-period lambda + 1/lambda",
                               reflection_triple=TRIPLE_BRACKETS, breathing=(-1.6, -1.07),
                               perpendicular_field=(-1.07, -0.62), time_energy=(1.9, 2.1)),
                scope="One copy per symmetry branch. Intervals label modes on the sampled small waves.",
                half_phase_convention="Positive half-return phase in turns after internal sign reversal.",
                matrix_order=["shear", "centroid_shift", "outer_field", "shear_velocity",
                              "centroid_shift_velocity", "outer_field_velocity"],
                auxiliary_matrix_order=["breathing", "collective_field", "perpendicular_outer_field",
                                        "breathing_velocity", "collective_field_velocity",
                                        "perpendicular_outer_field_velocity"],
                measurements=[measure(a, n) for a in AMPLITUDES for n in QUARTER_STEPS])


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, allow_nan=False))
