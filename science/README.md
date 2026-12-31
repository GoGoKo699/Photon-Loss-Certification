# Scientific account

The experiment receives copies of an unknown single-mode optical state after pure loss. In the calibrated experiment the transmissivity is known. The calibration theorem allows a fixed unknown transmissivity in a supplied interval. The goal is to infer the source parity at a prescribed point or to find whether the source has Wigner negativity anywhere, using only an energy or photon-tail promise.

For known loss, the upper and lower bounds match in logarithmic copy cost. With a fixed mean-energy budget and any fixed nonzero loss, the optimal cost is exponential in inverse parity accuracy. A uniform weak-loss theorem identifies the loss budget compatible with polynomial copy complexity. The prescribed-point result allows all collective quantum measurements, while a photon-counting reconstruction attains the order. Across phase space, the loss term grows from inverse accuracy to inverse accuracy squared in the logarithm of the copy count. A quadrature estimator achieves the global order.

## Reading route

1. [Model and precision laws](model.md): the access model, copy resource, estimation and certification promises, main statements and notation.
2. [Statistical limits](limits.md): the explicit positive-null hard pair, exact thinned divergence, collective-measurement converse and endpoint checks.
3. [Recovery from photon counts](recovery.md): the derivative continuation theorem, finite-confidence constrained fit, overflow handling and uniform loss bounds.
4. [Prescribed-point photon-tail promises](tail-promises.md): fixed higher moments, exponential moments and the resulting improved origin recovery rates.
5. [Global source-Wigner negativity](global-negativity.md): the asymmetric coherent-state converse, energy-based phase-space localization and bounded quadrature filter.
6. [Global photon-tail hierarchy](global-tail-promises.md): matching global copy laws for real power moments and stretched-exponential moments.
7. [Calibration threshold](calibration.md) shows when two sign classes can have identical outputs and how many copies suffice on the identifiable side of the calibration margin.
8. [Physical interpretation](interpretation.md) explains the mean-energy promise, the rare high-photon sector, loss scales and computational costs.

For attribution, read [related work](../references/RELATED_WORK.md) and the [bibliography](../references/REFERENCES.md). For independent finite checks of the formulas and optimization, use [verification](../verification/README.md).

For an optical introduction and a structured route through the argument, use the [Leonhardt bridge](../learning/LEONHARDT_BRIDGE.md) and [30-milestone map](../learning/MILESTONES.md).

## How the proofs fit together

The lower bound starts with Fock-diagonal states whose parities differ while their low moments agree. Loss makes their received count distributions exponentially close. Diluting the hard component keeps the source mean bounded. One member has a globally nonnegative Wigner function, so the same construction gives a certification converse. Since the received states commute, no collective POVM has more discrimination information than the full photon-count string.

For the upper bound, the output count distribution controls the source generating function on a disk inside its analytic domain. The mean-energy promise bounds its derivative. A harmonic-measure estimate followed by integration controls the parity boundary value. A finite linear program fits an energy-bounded input distribution to the observed finite histogram, including overflow. The inverse-continuity bound then controls its parity error.

For arbitrary-location negativity, a coherent-state superposition replaces the diagonal hard pair. A photon-tail promise limits the allowed lobe distance. On the upper side it sets a Fock cutoff for the concentration proof and hence the bandwidth of the loss-compensated quadrature estimator. With uncertain transmission the receiver inverts just the known outer channel. The remaining loss controls whether a negative fringe survives. The [calibration proof](calibration.md) charges both the distant lobe that creates the fringe and the extra light needed to hide it.

## How many calibration photons make negativity testable?

With unknown loss in [0,u], once u exceeds the masking threshold by a fixed factor, the least total calibration energy is of order u divided by the squared threshold, even for adaptive entangled pilots and unlimited source copies. [Proof](pilot-energy.md) · [Calculation](../verification/check_pilot_energy.py)
