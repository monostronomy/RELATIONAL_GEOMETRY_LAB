"""Exact exclusion of additional symmetric triangular equilibria in R-023 (SPDX-License-Identifier: MIT)."""

import unittest
from collections.abc import Callable
from fractions import Fraction as Q

Interval = tuple[Q, Q]
ONE = (Q(1), Q(1))
RHO = (Q(".6403"), Q(".6404"))
ROOT_P = (Q(".57"), Q(".58"))
ROOT_Q = (Q(".26"), Q(".28"))


def add(x: Interval, y: Interval) -> Interval:
    return x[0] + y[0], x[1] + y[1]


def sub(x: Interval, y: Interval) -> Interval:
    return x[0] - y[1], x[1] - y[0]


def mul(x: Interval, y: Interval) -> Interval:
    products = [a * b for a in x for b in y]
    return min(products), max(products)


def scale(c: Q | int, x: Interval) -> Interval:
    assert c >= 0
    return c * x[0], c * x[1]


def image(fn: Callable[[Q], Q], x: Interval) -> Interval:
    """Endpoint image for a function known to be monotone on the interval."""
    a, b = fn(x[0]), fn(x[1])
    return min(a, b), max(a, b)


def height(u: Q) -> Q:
    return 2 * u / (1 - u * u)


def sine(u: Q) -> Q:
    return 2 * u / (1 + u * u)


def cosine(u: Q) -> Q:
    return (1 - u * u) / (1 + u * u)


def terms(p: Interval, q: Interval) -> tuple[Interval, Interval, Interval]:
    h, z = image(height, p), image(height, q)
    g = scale(Q(1, 4), add(add(ONE, image(cosine, p)), mul(RHO, image(cosine, q))))
    return g, sub(scale(3, h), z), sub(scale(3, z), h)


def residuals(p: Interval, q: Interval) -> tuple[Interval, Interval]:
    g, a, b = terms(p, q)
    first = sub(add(scale(2, image(sine, p)), RHO), mul(g, a))
    second = sub(mul(RHO, sub(scale(2, image(sine, q)), ONE)), mul(g, b))
    return first, second


class DestinationCertificate(unittest.TestCase):
    def test_parameters_and_exact_root(self) -> None:
        sqrt2 = Q("1.414213"), Q("1.414214")
        sqrt3 = Q("1.732050"), Q("1.732051")
        for radicand, (lo, hi) in [(2, sqrt2), (3, sqrt3)]:
            self.assertLess(lo**2, radicand)
            self.assertGreater(hi**2, radicand)
        self.assertLess(RHO[0], (3 - 2 * sqrt2[1]) * (2 + sqrt3[0]))
        self.assertGreater(RHO[1], (3 - 2 * sqrt2[0]) * (2 + sqrt3[1]))
        self.assertLess(2 * (2 + RHO[1]), height(Q(5, 6)))
        self.assertTrue(ROOT_P[0] < 1 / sqrt3[1] < 1 / sqrt3[0] < ROOT_P[1])
        self.assertTrue(ROOT_Q[0] < 2 - sqrt3[1] < 2 - sqrt3[0] < ROOT_Q[1])

    def test_exhaustive_cover(self) -> None:
        def check(p: Interval, q: Interval, depth: int) -> tuple[int, int]:
            if p[1] <= q[0]:
                return 1, depth
            if (
                ROOT_P[0] <= p[0] <= p[1] <= ROOT_P[1]
                and ROOT_Q[0] <= q[0] <= q[1] <= ROOT_Q[1]
            ):
                return 1, depth
            if any(lo > 0 or hi < 0 for lo, hi in residuals(p, q)):
                return 1, depth

            self.assertLess(depth, 21, (p, q))
            if p[1] - p[0] >= q[1] - q[0]:
                mid = (p[0] + p[1]) / 2
                children = [((p[0], mid), q), ((mid, p[1]), q)]
            else:
                mid = (q[0] + q[1]) / 2
                children = [(p, (q[0], mid)), (p, (mid, q[1]))]
            first, second = (check(x, y, depth + 1) for x, y in children)
            return 1 + first[0] + second[0], max(first[1], second[1])

        side = Q(0), Q(5, 6)
        self.assertEqual(check(side, side, 0), (633, 21))

    def test_jacobian_on_root_box(self) -> None:
        def height_rate(u: Q) -> Q:
            return 2 * (1 + u * u) / (1 - u * u)**2

        def sine_rate(u: Q) -> Q:
            return 2 * (1 - u * u) / (1 + u * u)**2

        def minus_cosine_rate(interval: Interval) -> Interval:
            lo, hi = interval
            return 4 * lo / (1 + hi**2)**2, 4 * hi / (1 + lo**2)**2

        p, q = ROOT_P, ROOT_Q
        g, a, b = terms(p, q)
        dp = scale(Q(1, 4), minus_cosine_rate(p))
        dq = scale(Q(1, 4), mul(RHO, minus_cosine_rate(q)))
        hp, hq = mul(g, image(height_rate, p)), mul(g, image(height_rate, q))
        jacobian = (
            sub(add(scale(2, image(sine_rate, p)), mul(dp, a)), scale(3, hp)),
            add(mul(dq, a), hq),
            add(mul(dp, b), hp),
            sub(add(scale(2, mul(RHO, image(sine_rate, q))), mul(dq, b)), scale(3, hq)),
        )
        bounds = [("-6.52", "-5.82"), ("1.89", "2.06"), ("2.94", "3.19"), ("-1.93", "-1.64")]
        for (lo, hi), (lower, upper) in zip(jacobian, bounds, strict=True):
            self.assertLess(Q(lower), lo)
            self.assertLess(hi, Q(upper))
        self.assertGreater(Q("5.82") * Q("1.64"), Q("2.06") * Q("3.19"))


if __name__ == "__main__":
    unittest.main()
