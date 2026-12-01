"""Check the coherent-state and quadrature formulas in the global theorem."""

from decimal import Decimal, localcontext
from itertools import product
from math import pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import jv


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def overlap_trace(left, right):
    return sum(left[i][j] * right[j][i] for i, j in product(range(2), repeat=2))


def verify_coherent_pair():
    checked = 0
    with localcontext() as context:
        context.prec = 220
        tolerance = Decimal("1e-100")
        values = product((".25", "1", "4"), (".1", ".05", ".02"), (".05", ".2", ".5", ".9", ".99", "1"))
        for energy_text, depth_text, eta_text in values:
            energy, depth, eta = map(Decimal, (energy_text, depth_text, eta_text))
            s = 2 * depth
            t = (1 - s * s).sqrt()
            b_squared = energy / (8 * depth * depth)
            kappa = (-b_squared / 2).exp()
            if kappa > depth:
                continue
            z = 1 - 2 * s * t * kappa
            require(energy / (2 * z) <= energy, "alternative energy")
            require((kappa - 2 * s * t) / z <= -depth, "negative midpoint")

            g = (-eta * b_squared / 2).exp()
            k = (-(1 - eta) * b_squared / 2).exp()
            require(abs(g * k - kappa) < tolerance, "overlap factorization")
            h = (1 - g * g).sqrt()
            received_null = ((t * t + (s * g) ** 2, s * s * g * h), (s * s * g * h, (s * h) ** 2))
            cross = ((2 * g, h), (h, Decimal(0)))
            received_alt = tuple(
                tuple((received_null[i][j] - s * t * k * cross[i][j]) / z for j in range(2))
                for i in range(2)
            )
            require(abs(sum(received_alt[i][i] for i in range(2)) - 1) < tolerance, "alternative normalization")
            d = (s * t * h) ** 2
            det_null = determinant(received_null)
            det_alt = determinant(received_alt)
            require(abs(det_null - d) < tolerance, "null determinant")
            require(abs(det_alt - d * (1 - k * k) / (z * z)) < tolerance, "alternative determinant")
            require(abs(overlap_trace(received_null, received_alt) - (1 - 2 * d / z)) < tolerance, "overlap trace")
            fidelity = overlap_trace(received_null, received_alt) + 2 * max(Decimal(0), det_null * det_alt).sqrt()
            deficit = (2 * d / z) * k * k / (1 + (1 - k * k).sqrt())
            require(abs(1 - fidelity - deficit) < tolerance, "stable fidelity deficit")
            require(deficit <= 16 * depth * depth * k * k, "fidelity-deficit bound")
            checked += 1
    require(checked == 48, "coherent-pair case count")
    return checked


def kernel(radius):
    # Evaluate the inverse symplectic transform of the radial polynomial.
    if radius == 0:
        return 1 / (5 * pi)
    return (768 / pi) * jv(5, 2 * radius) / (2 * radius) ** 5


def verify_filter():
    mass = quad(lambda r: 2 * pi * r * kernel(r), 0, 500, limit=1000)[0]
    require(abs(mass - 1) < 1e-8, "radial kernel normalization")
    first_absolute_moment = quad(lambda r: 2 * pi * r * r * abs(kernel(r)), 0, 50, limit=1000)[0]
    require(0 < first_absolute_moment < 10, "partial first absolute moment")

    source = 0.35 - 0.2j
    cutoff = 4.0
    angles = 2 * pi * np.arange(128) / 128
    quadrature_angles = angles - pi / 2
    for alpha, eta in product((0, source, -0.15 + 0.4j), (0.15, 0.5, 0.9, 1.0)):
        expected, _ = quad(
            lambda r: r * (1 - (r / cutoff) ** 2) ** 4 * np.exp(-r * r / 2)
            * jv(0, 2 * r * abs(alpha - source)),
            0,
            cutoff,
        )
        received_mean = sqrt(2 * eta) * np.real(source * np.exp(-1j * quadrature_angles))

        def averaged_homodyne_weight(r):
            xi = r * np.exp(1j * angles)
            frequency = sqrt(2 / eta) * r
            phases = alpha * np.conj(xi) - np.conj(alpha) * xi + 1j * frequency * received_mean
            gaussian = (1 - eta) * r * r / (2 * eta) - frequency * frequency / 4
            return r * (1 - (r / cutoff) ** 2) ** 4 * np.mean(np.exp(gaussian + phases).real)

        actual, _ = quad(averaged_homodyne_weight, 0, cutoff)
        require(abs(actual - expected) < 1e-10, "compensated quadrature integral")

    # With a broad frequency disk the smoothed vacuum parity tends to one.
    for cutoff in (12.0, 24.0):
        value, _ = quad(lambda r: r * (1 - (r / cutoff) ** 2) ** 4 * np.exp(-r * r / 2), 0, cutoff)
        require(0 < 1 - value <= 8 / cutoff ** 2, "lossless vacuum cutoff bias")


def main():
    coherent_cases = verify_coherent_pair()
    verify_filter()
    print(f"Global-negativity formulas passed {coherent_cases} coherent-pair and 12 filter checks.")


if __name__ == "__main__":
    main()
