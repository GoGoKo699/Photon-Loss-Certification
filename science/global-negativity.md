# Finding source Wigner negativity after loss

Known loss has a greater statistical cost when the negative fringe can occur anywhere in phase space. A source with bounded mean photon number can maintain a fringe of depth proportional to $`\delta`$ at distance proportional to $`1/\delta`$. Loss suppresses the coherence responsible for that fringe. A phase-space estimate from quadrature measurements attains the resulting order.

## Task and theorem

For a single optical mode, let $`D(\alpha)=\exp(\alpha a^\dagger-\bar\alpha a)`$ be the displacement, and $`\Pi=(-1)^{a^\dagger a}`$ the photon parity. Set

```math
f_\rho(\alpha)=\mathrm{Tr}[\rho D(\alpha)\Pi D(\alpha)^\dagger],
\qquad W_\rho(\alpha)=\frac{2}{\pi}f_\rho(\alpha).
```

The source satisfies $`\mathrm{Tr}(\rho a^\dagger a)\le E`$. The receiver obtains $`N`$ independent copies of $`\mathcal L_\eta(\rho)`$, where $`\eta`$ is known. No source-side operation or environment access is available. The null is $`f_\rho\ge0`$ everywhere. The alternative has $`f_\rho(\alpha)\le-\delta`$ at some $`\alpha\in\mathbb C`$. The test returns a decision with both worst-case errors at most $`1/3`$.

**Global certification theorem.** For each fixed $`E\gt0`$ and $`\eta_0\gt0`$, the minimum copy count satisfies, for sufficiently small $`\delta\gt0`$ and uniformly over $`\eta\in[\eta_0,1]`$,

```math
\log N_{\mathrm{global}}
=\Theta_{E,\eta_0}\!\left(\log\frac1\delta+\frac{1-\eta}{\delta^2}\right).
```

The lower bound permits arbitrary collective receiving measurements. The upper uses single-copy quadrature measurements. Under the alternative, it can also return a point where the source parity is strictly negative. This is an order for the logarithm of the copy count. Quadrature resolution, phase precision and processing time are separate resources.

## An asymmetric coherent superposition gives the lower bound

Take $`s=2\delta`$, $`t=\sqrt{1-s^2}`$ and a positive real $`b`$ with $`b^2=E/(8\delta^2)`$. Write $`\kappa=\langle 0|b\rangle=e^{-b^2/2}`$ for the coherent-state overlap. Define the null and alternative by

```math
\rho_0=t^2|0\rangle\langle0|+s^2|b\rangle\langle b|,
\qquad
\rho_1=\frac{(t|0\rangle-s|b\rangle)(t\langle0|-s\langle b|)}{Z},
\qquad Z=1-2st\kappa.
```

Each coherent lobe has a positive Gaussian Wigner function. The null has mean photon number $`s^2b^2=E/2`$. The cross term of the number operator vanishes because one lobe is vacuum. The alternative has mean $`E/(2Z)\le E`$ once $`Z\ge1/2`$. Reflection about $`b/2`$ interchanges the two lobes with no phase for real $`b`$, so

```math
f_{\rho_0}(b/2)=\kappa,
\qquad f_{\rho_1}(b/2)=\frac{\kappa-2st}{Z}\le-\delta.
```

For example, for $`\delta\le1/8`$ and $`\kappa\le\delta`$, the last inequality and $`Z\ge1/2`$ both hold. Any fixed positive energy permits this construction at sufficiently small $`\delta`$.

The pure-loss beam splitter maps $`|b\rangle|0\rangle`$ to $`|\sqrt\eta b\rangle|\sqrt{1-\eta}b\rangle`$. Write $`g=e^{-\eta b^2/2}`$ for the overlap of the received lobes, $`k=e^{-(1-\eta)b^2/2}`$ for the overlap of the environment lobes, and $`\sigma_j=\mathcal L_\eta(\rho_j)`$. The null still has the same two mixture weights on the received lobes. The alternative has the same diagonal weights divided by $`Z`$ and cross terms with coefficient $`-stk/Z`$. The identity $`gk=\kappa`$ preserves the input normalization.

Use the two-dimensional span of the received states $`|u\rangle=|0\rangle`$ and $`|v\rangle=|\sqrt\eta b\rangle`$. In the orthonormal basis starting at $`u`$, the second state has coordinates $`(g,\sqrt{1-g^2})`$. With $`d=s^2t^2(1-g^2)`$ one obtains

```math
\det\sigma_0=d,
\qquad \det\sigma_1=\frac{d(1-k^2)}{Z^2},
\qquad \mathrm{Tr}(\sigma_0\sigma_1)=1-\frac{2d}{Z}.
```

In dimension two the squared fidelity $`F`$ is $`\mathrm{Tr}(\sigma_0\sigma_1)+2\sqrt{\det\sigma_0\det\sigma_1}`$. This follows by expanding the square of the sum of square roots of the two eigenvalues of $`\sqrt{\sigma_0}\sigma_1\sqrt{\sigma_0}`$. Thus

```math
1-F=\frac{2d}{Z}\left(1-\sqrt{1-k^2}\right)
\le 16\delta^2\exp\!\left(-\frac{(1-\eta)E}{8\delta^2}\right).
```

A test with both errors at most $`1/3`$ requires half trace distance at least $`1/3`$ between the two product states. The fidelity bound and multiplicativity give half trace distance at most $`\sqrt{1-F^N}\le\sqrt{N(1-F)}`$. Consequently

```math
N\ge\frac{1}{144\delta^2}\exp\!\left(\frac{(1-\eta)E}{8\delta^2}\right).
```

## Energy localizes the search and controls smoothing

Write $`X_\theta=(e^{-i\theta}a+e^{i\theta}a^\dagger)/\sqrt2`$. Its conjugate quadrature satisfies $`X_\theta^2+X_{\theta+\pi/2}^2=2a^\dagger a+1`$. Therefore each quadrature second moment is at most $`2E+1`$. For $`\alpha=re^{i\theta}`$ the displaced parity exchanges the two spectral halfspaces of $`X_\theta`$ at $`\sqrt2 r`$. The quadrature representation has no atom at the boundary. If $`p`$ is the probability of the upper halfspace, Cauchy–Schwarz on the two components of any purification gives $`|f_\rho(\alpha)|\le2\sqrt{p(1-p)}`$. The second-moment bound gives $`p\le(2E+1)/(2r^2)`$. In particular, all points with $`|f_\rho|\ge\delta`$ lie in the disk of radius $`2\sqrt{2E+1}/\delta`$.

Displacement covariance also gives a global Lipschitz bound. For a purification $`|\Psi\rangle`$ of $`\rho`$, $`D(h)`$ is the exponential of a quadrature times $`i\sqrt2|h|`$. The spectral inequality $`|e^{iu}-1|\le |u|`$ bounds $`\|(D(h)-I)|\Psi\rangle\|\le\sqrt{2(2E+1)}|h|`$. Partial trace and the trace distance of pure states then give

```math
|f_\rho(\alpha+h)-f_\rho(\alpha)|
\le \|D(h)\rho D(h)^\dagger-\rho\|_1
\le L|h|,
\qquad L=2\sqrt{2(2E+1)}.
```

The energy bound is used on the undisplaced source. The Lipschitz constant is uniform in $`\alpha`$.

## A bounded quadrature estimate on a finite grid

Define $`\chi_\rho(\xi)=\mathrm{Tr}[\rho D(\xi)]`$ and use the radial frequency cutoff $`\psi(\xi)=(1-|\xi|^2)_+^4`$. In the symplectic Fourier convention

```math
K(z)=\frac{1}{\pi^2}\int_{\mathbb C}\psi(\xi)e^{z\bar\xi-\bar z\xi}\,d^2\xi,
\qquad K_T(z)=T^2K(Tz),
```

$`\int K=1`$ because $`\psi(0)=1`$. The cutoff and its first three derivatives match zero at the boundary, so four integrations by parts give $`|K(z)|=O((1+|z|)^{-4})`$. For this bound integrate along a Cartesian coordinate of size at least $`|z|/\sqrt2`$ in the rotated Fourier phase. Its corresponding weak fourth derivative is integrable. Thus $`M=\int |z||K(z)|\,d^2z`$ is finite, and the difference between $`f_\rho`$ and $`K_T*f_\rho`$ is at most $`LM/T`$ everywhere.

Weyl inversion with the stated parity convention gives

```math
(K_T*f_\rho)(\alpha)=\frac1{2\pi}\int_{|\xi|\le T}
\psi(\xi/T)e^{\alpha\bar\xi-\bar\alpha\xi}\chi_\rho(\xi)\,d^2\xi.
```

For finite Fock support the characteristic function is a polynomial times a Gaussian and the usual Fourier inversion applies. For a general state, approximate in trace norm by normalized Fock compressions. Parity and Weyl displacements have norm one, $`K_T`$ is integrable, and the integral has compact frequency support. These facts extend the identity by continuity.

To estimate this integral, sample $`\xi`$ uniformly in the disk of radius $`T`$. A single quadrature measurement on a received copy gives a value $`x`$ with $`\mathbb E[e^{i\sqrt{2/\eta}|\xi|x}\mid\xi]=\chi_{\mathcal L_\eta(\rho)}(\xi/\sqrt\eta)`$. For $`\xi=|\xi|e^{i\theta}`$ the needed quadrature is $`X_{\theta-\pi/2}`$. The pure-loss relation is

```math
\chi_{\mathcal L_\eta(\rho)}(\xi/\sqrt\eta)
=\chi_\rho(\xi)e^{-(1-\eta)|\xi|^2/(2\eta)}.
```

For each grid point $`\alpha`$, average the real part of

```math
\frac{T^2}{2}\psi(\xi/T)e^{(1-\eta)|\xi|^2/(2\eta)}
  e^{\alpha\bar\xi-\bar\alpha\xi+i\sqrt{2/\eta}|\xi|x}.
```

Its expectation is the smoothed parity, and each term is bounded in magnitude by $`B=(T^2/2)e^{(1-\eta)T^2/(2\eta)}`$. One quadrature sample can update every grid point. Choose $`T\ge8LM/\delta`$ with $`T=\Theta_E(1/\delta)`$, and take a net over the localization disk with distance to its nearest grid point at most $`\delta/(8L)`$. It has $`J=O_E(\delta^{-4})`$ points. Hoeffding's inequality and a union bound make the sampling error simultaneously at most $`\delta/8`$ with probability at least $`2/3`$, using $`O(B^2\delta^{-2}\log(6J))`$ copies.

Declare the alternative if any estimate is below $`-\delta/2`$. The error bound is sufficient because the combined smoothing and sampling error is at most $`\delta/4`$ and a true negative point of depth $`\delta`$ has a grid point of depth at least $`7\delta/8`$. Any selected point then has true parity below $`-\delta/4`$ on the same good event. Taking logarithms of the copy count gives the claimed uniform upper bound.

## What the phase-space range changes

The [prescribed-origin result](model.md#theorem-positive-null-certification) has a loss term of order $`(1-\eta)/\delta`$ when $`E\gt1/2`$. For the global test, the hard pair already works when its growing midpoint is disclosed in advance. The dominant cost therefore comes from what the fixed mean budget permits at distant locations. The grid contributes only logarithmically to the number of copies needed for simultaneous concentration. Polynomial copy complexity for the global task holds precisely when $`1-\eta=O(\delta^2\log(1/\delta))`$. At zero loss the bounds give polynomial copy complexity without specifying its exact power.

[Related work](../references/RELATED_WORK.md) credits noisy-homodyne deconvolution and compares its smoothness assumptions. [Finite checks](../verification/README.md) verify the two-dimensional fidelity and the normalization and loss compensation of the quadrature filter.

[Global photon-tail promises](global-tail-promises.md) gives matching copy laws under stronger or weaker real power moments and under stretched-exponential moments. It uses a Fock cutoff in the proof to connect the photon tail directly to the bandwidth required for quadrature recovery.
