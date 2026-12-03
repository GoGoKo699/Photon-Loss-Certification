"""Finite checks for the global photon-tail certification proof."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh, svdvals
from scipy.special import eval_genlaguerre, eval_hermite, gammaln, logsumexp
from scipy.stats import poisson


def displacement_block(cutoff, displacement):
    """Exact Fock matrix elements of a real displacement, evaluated numerically."""
    block = np.empty((cutoff + 1, cutoff + 1))
    for row, column in np.ndindex(block.shape):
        low, high = sorted((row, column))
        prefactor = math.exp(
            (gammaln(low + 1) - gammaln(high + 1) - displacement**2) / 2
        )
        signed_displacement = -displacement if row < column else displacement
        block[row, column] = (
            prefactor
            * signed_displacement ** (high - low)
            * eval_genlaguerre(low, high - low, displacement**2)
        )
    return block


def oscillator(index, position):
    log_norm = (math.log(math.pi) / 2 + index * math.log(2) + gammaln(index + 1)) / 2
    return math.exp(-position**2 / 2 - log_norm) * eval_hermite(index, position)


def check_compressed_operators():
    displacement_ratios = []
    tail_ratios = []
    for cutoff in (0, 1, 2, 4, 8, 16):
        for factor in (4, 5, 6):
            displacement = max(factor - 3, factor * math.sqrt(cutoff))
            gap = displacement / math.sqrt(2) - math.sqrt(2 * cutoff)
            bound = 2 * math.exp(-gap**2 / 2)
            norm = svdvals(displacement_block(cutoff, displacement))[0]
            displacement_ratios.append(norm / bound)

        for gap in (0.5, 1, 2):
            threshold = math.sqrt(2 * cutoff) + gap
            block = np.empty((cutoff + 1, cutoff + 1))
            for row, column in np.ndindex(block.shape):
                block[row, column] = quad(
                    lambda x: oscillator(row, x) * oscillator(column, x),
                    threshold,
                    np.inf,
                    epsabs=1e-18,
                )[0]
            tail_ratios.append(eigvalsh(block)[-1] / math.exp(-gap**2))

    if max(displacement_ratios + tail_ratios) > 1 + 1e-12:
        raise AssertionError("A compressed operator exceeds its upper bound")
    return max(displacement_ratios), max(tail_ratios)


def check_cat(delta, mean, log_score):
    weight = 4 * delta**2
    contrast = 2 * math.sqrt(weight * (1 - weight))
    overlap = math.exp(-mean / 2)
    normalization = 1 - contrast * overlap
    midpoint_parity = (overlap - contrast) / normalization
    # Retain more than twenty Poisson standard deviations past the mean.
    photon_numbers = np.arange(1, int(mean + 20 * math.sqrt(mean) + 200))
    excess_moment = (
        math.exp(logsumexp(poisson.logpmf(photon_numbers, mean) + log_score(photon_numbers)))
        * weight
        / normalization
    )
    if midpoint_parity > -delta or excess_moment > 1:
        raise AssertionError((delta, mean, midpoint_parity, excess_moment))

    for eta in (0.05, 0.35, 0.65, 1):
        received = math.exp(-eta * mean / 2)
        environment_squared = math.exp(-(1 - eta) * mean)
        orthogonal = math.sqrt(1 - received**2)
        vacuum = np.array([1.0, 0.0])
        lobe = np.array([received, orthogonal])
        null = (1 - weight) * np.outer(vacuum, vacuum) + weight * np.outer(lobe, lobe)
        cross = np.outer(vacuum, lobe) + np.outer(lobe, vacuum)
        alternative = (null - contrast * math.sqrt(environment_squared) * cross / 2) / normalization
        if eta == 1:
            # Exact purity avoids a spurious square root of a roundoff determinant.
            direct_deficit = 1 - np.trace(null @ alternative)
        else:
            direct_deficit = 1 - qubit_fidelity(null, alternative)
        stable_deficit = (
            2 * weight * (1 - weight) * orthogonal**2 * environment_squared
            / (normalization * (1 + math.sqrt(1 - environment_squared)))
        )
        if not math.isclose(direct_deficit, stable_deficit, abs_tol=2e-12, rel_tol=1e-9):
            raise AssertionError((eta, direct_deficit, stable_deficit))
        if stable_deficit > 16 * delta**2 * environment_squared:
            raise AssertionError((eta, delta, mean))

    return midpoint_parity, excess_moment


def qubit_fidelity(first, second):
    determinant_product = np.linalg.det(first) * np.linalg.det(second)
    return np.trace(first @ second) + 2 * math.sqrt(max(0.0, determinant_product))


def check_exponential_endpoint():
    # These fixed p values include a tight budget above the vacuum moment.
    count = 0
    for p in (0.02, 0.08, 0.18):
        coherence = math.sqrt(p * (1 - 2 * p))
        origin = -coherence / (2 * p)
        gaussian = math.exp(-2 * origin**2)
        null = np.array([[1 - p, coherence], [coherence, p]])
        for point in (origin, origin + 0.4 + 0.25j, 0.0, 1 - 0.1j):
            polynomial = 1 - 2 * p + 4 * p * abs(point)**2 + 4 * coherence * np.real(point)
            if not math.isclose(polynomial, 4 * p * abs(point - origin)**2, abs_tol=1e-13):
                raise AssertionError("Wigner-positive square identity failed")

        for relative_shift in (0.001, 0.01, 0.05):
            margin = math.sqrt(p * (1 - p)) - coherence
            shift = relative_shift * margin
            delta = 4 * abs(origin) * gaussian * shift
            alternative = null + np.array([[0, shift], [shift, 0]])
            parity_at_zero = gaussian * (
                1 - 2 * p + 4 * p * origin**2 + 4 * alternative[0, 1] * origin
            )
            if eigvalsh(alternative)[0] <= 0 or not math.isclose(
                parity_at_zero, -delta, rel_tol=1e-8, abs_tol=2e-15
            ):
                raise AssertionError("The endpoint alternative is infeasible")
            # Rationalizing the determinant term avoids subtracting two close fidelities.
            root = math.sqrt(np.linalg.det(alternative))
            deficit = shift**2 * (1 + ((2 * coherence + shift) / (p + root))**2)
            if not math.isclose(1 - qubit_fidelity(null, alternative), deficit, abs_tol=2e-15):
                raise AssertionError("The endpoint's stable fidelity formula failed")
            count += 1
    return count


def main():
    displacement_ratio, tail_ratio = check_compressed_operators()
    print(f"18 projected displacement checks, maximum bound ratio {displacement_ratio:.6f}")
    print(f"18 projected quadrature-tail checks, maximum bound ratio {tail_ratio:.6f}")

    count = 0
    for order in (0.75, 1.5):
        for delta in (0.02, 0.01, 0.005):
            check_cat(delta, 0.1 * delta ** (-2 / order), lambda n: order * np.log(n))
            count += 1
    for delta in (0.02, 0.01, 0.005, 0.0025):
        mean = math.log(1 / delta)**2
        parity, budget = check_cat(delta, mean, lambda n: np.log(np.expm1(np.sqrt(n))))
        print(f"Square-root exponential moment, δ={delta:g}, parity={parity:.8f}, excess={budget:.8f}")
        count += 1
    print(f"{count} coherent-pair promise checks and {4 * count} output-fidelity checks")
    print(f"{check_exponential_endpoint()} full exponential moment endpoint checks")


if __name__ == "__main__":
    main()
