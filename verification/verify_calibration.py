"""Finite checks of residual attenuation and the Wigner calibration threshold."""

from itertools import product
from math import comb, exp, factorial, log, pi, sqrt

import numpy as np
from scipy.linalg import expm
from scipy.special import eval_hermite, roots_hermite


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def received_amplitudes(psi, q):
    """Rows index receiver occupation, columns index lost photons."""
    size = len(psi)
    amp = np.zeros((size, size), dtype=complex)
    for n, coeff in enumerate(psi):
        for j in range(n + 1):
            amp[j, n-j] = coeff * sqrt(comb(n, j) * q**j * (1-q)**(n-j))
    return amp


def direct_parity(psi, q, beta, size):
    """Mix with vacuum, displace only the received field, measure number parity."""
    amp = received_amplitudes(psi, q)
    pad = np.pad(amp, ((0, size-len(psi)), (0, 0)))
    a = np.diag(np.sqrt(np.arange(1, size)), 1)
    u = -sqrt(q) * beta
    displaced = expm(u*a.T - np.conj(u)*a) @ pad
    return np.sum(np.abs(displaced)**2 * (-1)**np.arange(size)[:, None])


def mehler_parity(psi, q, beta, order):
    """Integrate the position-space kernel on the input wavefunction."""
    x, p = sqrt(2) * np.array([beta.real, beta.imag])
    nodes, weights = roots_hermite(order)
    u = sqrt((1-q)/q) * nodes[:, None]
    d = sqrt(q) * nodes[None, :]

    def polynomial(z):
        return sum(amplitude * eval_hermite(n, z) / sqrt(2**n * factorial(n))
                   for n, amplitude in enumerate(psi))

    # Wavefunction factors exp(-d²) combine with the Mehler weight to
    # give exp(-d²/q). Both node weights are exp(-node²).
    entries = (polynomial(x+u+d).conj() * polynomial(x+u-d)
               * np.exp(2j*p*d - (x+u)**2))
    return (weights @ entries @ weights).real / (pi * sqrt(q))


def verify_kernel():
    states = ([1], [0, 1], [1, 1j, .7, -.23j], [1j, .3, -.5, .1j, 1])
    cases = product(states, (.65, .8, .976), (0j, .61+.44j, .3-.17j))
    largest = 0.0
    count = 0
    signs = set()
    for coeff, q, beta in cases:
        psi = np.array(coeff, dtype=complex) / np.linalg.norm(coeff)
        ref = direct_parity(psi, q, beta, 66)
        low = direct_parity(psi, q, beta, 40)
        pred = mehler_parity(psi, q, beta, 64)
        coarse = mehler_parity(psi, q, beta, 48)
        error = max(abs(ref - val) for val in (pred, coarse, low))
        require(error < 1e-10, f"displaced parity mismatch at {coeff}, {q}, {beta}")
        largest = max(error, largest)
        signs.add(np.sign(ref))
        count += 1
    require({-1, 1}.issubset(signs), "both parity signs required")
    print(f"Beam splitter and Mehler kernel agree in {count} cases "
          f"(maximum discrepancy {largest:.3g}).")


def verify_overlap():
    """Check the exact energy and interference inequalities at finite depths."""
    count = 0
    for energy, L in product((.25, 1., 4.), (8., 12., 16., 24.)):
        delta = exp(-L)
        y = 1 - 1/L
        b2 = 4 * energy * y / delta**2
        s = delta * (1 + 3*delta) / 2
        h = sqrt(1-s*s)
        # For these cases exp(-b²/2) is below exp(-10^6), negligible
        # relative to the tested margins. Double precision rounds it to zero.
        require(b2 / 2 > 1e6, "input lobe overlap bound")
        gamma = exp(-b2/2)
        z = 1 - 2*s*h*gamma
        cat_energy = s*s*b2/z
        m = (energy - cat_energy) / (b2/4 - cat_energy)
        require(0 < m < 1, "mixture probabilities")
        mean = (1-m)*cat_energy + m*b2/4
        require(abs(mean/energy - 1) < 1e-12, "mixture mean")
        source = (1-m)*(gamma - 2*s*h)/z + m
        require(source < -delta, "input negative midpoint")
        for margin in (-1, 1):
            K = L + log(L) + 1 + margin
            w = K * delta**2 / (2*energy)
            require(0 < w < .5, "residual loss range")
            fringe = (1-m)*2*s*h*exp(-w*b2/2)/z
            midpoint = (1-m)*exp(-(1-w)*b2/2)/z + m - fringe
            if margin > 0:
                require(fringe < m and midpoint > 0, "global envelope domination")
            else:
                require(midpoint < 0, "surviving midpoint")
            count += 1
    print(f"Mixture energy, source gap and residual fringe verified in {count} cases.")


if __name__ == "__main__":
    verify_kernel()
    verify_overlap()
