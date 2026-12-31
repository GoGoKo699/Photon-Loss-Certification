# Photon-Loss Certification

**Can a detector distinguish a Wigner-negative source from a Wigner-positive one when some light is lost?** With calibrated loss the answer depends on the copy budget. With an uncertain transmission efficiency the two sources can produce exactly the same received quantum state.

We study one optical mode with mean photon number at most $`E`$. The null has nonnegative Wigner function everywhere. The alternative has displaced parity at most $`-\delta`$ at the origin or, in the global test, somewhere in phase space. Only received copies are available. All lower bounds allow collective measurements.

## How accurate must the calibration be?

Suppose the same unknown transmissivity applies to every copy, with supplied interval $`[\eta_-,\eta_+]`$ bounded away from zero. Let $`w=1-\eta_-/\eta_+`$ and $`L=\log(1/\delta)`$. For fixed $`E\gt0`$, the smallest relative width permitting identical outputs in the global test satisfies

```math
w_c=\frac{\delta^2}{2E}\bigl(L+\log L+1+o(1)\bigr).
```

At or above this threshold no amount of data can identify the source's sign class uniformly. Below it a finite test exists. For $`2Ew/\delta^2`$ below $`L+\log L+1`$ by any fixed positive margin, the global test retains the calibrated logarithmic copy cost at $`\eta_-`$.

The obstruction is a distant interference fringe. A weak coherent component at its midpoint can cover the fringe after a little additional loss. The converse bounds the energy left for that component once the fringe has reached a given distance. For the prescribed origin and $`E\gt1/2`$, the critical width is instead of order $`\delta`$. [Calibration theorem, construction and proof](science/calibration.md)

## At a prescribed point with known loss

Let $`E`$ be the fixed mean source photon-number bound, $`\eta`$ the transmissivity, and $`\delta`$ the required input-parity accuracy. For $`E\gt 0`$ and transmissivity bounded below by a positive constant,

```math
\log N_{\mathrm{est}}
=\Theta_{E,\eta_0} \left(
\log\frac1\delta+\frac{1-\eta}{\delta}
\right),
\qquad \eta\in[\eta_0,1].
```

At any fixed $`0\lt \eta\lt 1`$, this is an exponential copy cost in $`1/\delta`$. At $`\eta=1`$, direct parity measurement has the usual quadratic cost. For fixed $`E\gt 1/2`$, the same logarithmic order holds for distinguishing a globally Wigner-positive state from a state with input parity at most $`-\delta`$ at the origin. The convention is $`W_\rho(0)=2\mathrm{Tr}(\Pi\rho)/\pi`$.

| Question | Answer and proof route |
|---|---|
| Can joint quantum measurements avoid the obstruction? | The commuting hard pair gives a converse for every output POVM. [Limits](science/limits.md) |
| Can a regularized procedure attain the rate? | A derivative-continuation bound and finite constrained fit provide a matching upper. [Recovery](science/recovery.md) |
| How much loss permits polynomial copy complexity? | At fixed energy, the loss must be of order at most accuracy times the logarithm of inverse accuracy. [Precise theorem](science/model.md) |
| Do stronger photon-tail promises help? | Higher moments improve the rate. An exponential-moment promise gives a polynomial upper. [Tail promises](science/tail-promises.md) |
| What is the physical limitation? | The result measures what energy information alone guarantees, including rare high-photon-number sectors. [Interpretation](science/interpretation.md) |

## Across phase space with known loss

For fixed $`E\gt 0`$, distinguishing a globally Wigner-positive source from one with parity at most $`-\delta`$ somewhere requires a copy budget satisfying

```math
\log N_{\mathrm{global}}
=\Theta_{E,\eta_0}\left(
\log\frac1\delta+\frac{1-\eta}{\delta^2}
\right),
\qquad \eta\in[\eta_0,1].
```

A weak coherent lobe can carry a negative fringe of depth proportional to $`\delta`$ far from the origin while respecting the mean-energy bound. Loss suppresses its coherence. Bounded quadrature estimates attain the matching order and can locate a negative point. [Global certification proof](science/global-negativity.md)

These rates specify the order of the logarithm of the copy cost. Computation, photon-number resolution and quadrature precision have their own costs.

The required copies change sharply with the source tail. With a fixed real moment $`\mathrm{Tr}(\rho\hat n^s)\le M_s`$, $`s\gt0`$, the global log copy cost is $`\Theta(\log(1/\delta)+(1-\eta)\delta^{-2/s})`$. With $`\mathrm{Tr}(\rho e^{\lambda\hat n^\kappa})\le B`$, $`0\lt\kappa\le1`$, it is $`\Theta(\log(1/\delta)+(1-\eta)[\log(1/\delta)]^{1/\kappa})`$. At fixed nonzero loss an ordinary exponential moment gives a polynomial copy cost. Every stretched exponent below one gives a superpolynomial cost. [Global photon-tail hierarchy](science/global-tail-promises.md)

## Read the science

Start with the [scientific overview](science/README.md), then the [model and main statements](science/model.md). The proofs cover [prescribed-point limits](science/limits.md), [photon-count recovery](science/recovery.md), [prescribed-point tail promises](science/tail-promises.md), [global certification](science/global-negativity.md), [global tail promises](science/global-tail-promises.md) and [uncertain transmission](science/calibration.md).

The [related-work comparison](references/RELATED_WORK.md) separates the known instability of inverse parity reconstruction and the inherited statistical methods from the mean-constrained minimax theorem proved here. The [bibliography](references/REFERENCES.md) provides primary sources.

## Learn the project

The [learning route](learning/README.md) connects optical state measurement to the precision law through [30 milestones](learning/MILESTONES.md). Its single educational anchor is Ulf Leonhardt's *Measuring the Quantum State of Light* (1997). The [source-to-project bridge](learning/LEONHARDT_BRIDGE.md) gives the relevant reading, a worked photon-loss example and the additional statistical and analytic ingredients supplied by this project.

## Reproduce the checks

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_photon_loss.py
python verification/verify_global_negativity.py
python verification/verify_global_tail_promises.py
python verification/verify_calibration.py
```

The [verification guide](verification/README.md) describes the exact rational identities, finite linear programs, coherent-state fidelities, quadrature checks and independent beam-splitter calculation. The [saved numerical report](verification/results.json) records the prescribed-point examples and their environment. The analytical proofs establish the universal statements.

## How many calibration photons make negativity testable?

With unknown loss in [0,u], once u exceeds the masking threshold by a fixed factor, the least total calibration energy is of order u divided by the squared threshold, even for adaptive entangled pilots and unlimited source copies.

[Proof and scope](science/pilot-energy.md) · [Reproduce the calculation](verification/README.md#pilot-energy)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
