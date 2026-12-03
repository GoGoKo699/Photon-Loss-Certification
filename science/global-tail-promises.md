# Photon-tail thresholds for global Wigner certification

[Scientific overview](README.md) · [Global mean-energy test](global-negativity.md) · [Prescribed-point tail laws](tail-promises.md)

How does a quantitative photon-tail guarantee change the cost of finding a negative Wigner fringe through a fixed loss channel? For each power moment, searching anywhere in phase space doubles the power of inverse accuracy in the loss term compared with the corresponding prescribed-origin law. A stretched-exponential moment gives a second hierarchy, with ordinary exponential moments giving polynomial copy complexity.

## Model and result

The [global test](global-negativity.md#task-and-theorem) takes independent copies of $`\mathcal L_\eta(\rho)`$, where the pure-loss transmissivity $`\eta`$ is known. It distinguishes a globally nonnegative input Wigner function from one with displaced parity $`f_\rho(\alpha)\le -\delta`$ somewhere. Both worst-case error probabilities must be at most $`1/3`$. Write $`\nu=1-\eta`$ and $`\ell=\log(1/\delta)`$. Fix $`\eta_0\in(0,1]`$.

| Source promise | Optimal log copy count, uniformly for $`\eta\in[\eta_0,1]`$ |
| --- | --- |
| $`\mathrm{Tr}(\rho\hat n^s)\le M_s`$ for fixed real $`s\gt0`$ and $`M_s\gt0`$ | $`\Theta(\ell+\nu\delta^{-2/s})`$ |
| $`\mathrm{Tr}(\rho e^{\lambda\hat n^\kappa})\le B`$ for fixed $`0\lt\kappa\le1`$, $`\lambda\gt0`$ and $`B\gt1`$ | $`\Theta(\ell+\nu\ell^{1/\kappa})`$ |

Constants and the sufficiently small accuracy threshold may depend on the fixed promise and on $`\eta_0`$. The lower bounds permit arbitrary collective receiver measurements. The upper uses one quadrature measurement per copy and can locate a point with $`f_\rho\le-\delta/4`$ with probability at least $`2/3`$ under the alternative. Source preparation and environment access are not supplied. The result counts copies. Quadrature resolution and computation are separate resources.

For a power moment, polynomial copy complexity along a varying-loss schedule holds precisely when $`\nu=O(\delta^{2/s}\ell)`$. For a stretched-exponential moment it holds precisely when $`\nu=O(\ell^{1-1/\kappa})`$. In particular, any fixed loss gives a superpolynomial cost for $`\kappa\lt1`$ and a polynomial cost at $`\kappa=1`$. The logarithmic order at that endpoint does not specify the optimal polynomial power.

## Lower bounds from distant coherence

Use the [asymmetric coherent pair](global-negativity.md#an-asymmetric-coherent-superposition-gives-the-lower-bound) with distant lobe $`|b\rangle`$, real $`b\gt0`$, lobe probability $`w=4\delta^2`$, and vacuum weight $`1-w`$. The null is the incoherent mixture. The alternative is the normalized destructive superposition with amplitudes $`\sqrt{1-w}`$ and $`-\sqrt w`$ and normalization $`Z=1-2\sqrt{w(1-w)}e^{-b^2/2}`$. Put $`\mu=b^2`$. Whenever $`e^{-\mu/2}\le\delta`$ and $`\delta\le1/8`$, the alternative has parity at most $`-\delta`$ at $`b/2`$ and $`Z\ge1/2`$. The exact two-dimensional output fidelity gives the same bound for this choice of $`\mu`$:

```math
1-F\bigl(\mathcal L_\eta(\rho_0),\mathcal L_\eta(\rho_1)\bigr)
\le 16\delta^2 e^{-\nu\mu}.
```

Thus at least $`(144\delta^2)^{-1}e^{\nu\mu}`$ copies are needed by fidelity multiplicativity and the trace-distance testing condition. For a nonnegative photon score $`G(\hat n)`$ with $`G(0)=0`$, the two source expectations are $`w\mathbb E G(P_\mu)`$ and $`w\mathbb E G(P_\mu)/Z`$, where $`P_\mu`$ is Poisson with mean $`\mu`$. The vacuum matrix element and the vacuum–lobe cross terms vanish.

For each real $`s\gt0`$ and $`\mu\ge1`$, $`\mathbb E P_\mu^s\le C_s\mu^s`$. Take an integer $`m\ge s`$, use the polynomial formula for the $`m`$th Poisson moment, and apply the power-mean inequality. Then $`\mu=c\delta^{-2/s}`$ meets the promise for sufficiently small fixed $`c\gt0`$, and the midpoint condition holds for all sufficiently small $`\delta`$.

For $`0\lt\kappa\lt1`$, take $`G(n)=e^{\lambda n^\kappa}-1`$. Concavity gives $`n^\kappa\le(1-\kappa)\mu^\kappa+\kappa\mu^{\kappa-1}n`$. The Poisson generating function and $`e^u-1\le u e^{\lambda\kappa}`$ for $`0\le u\le\lambda\kappa`$ give, for $`\mu\ge1`$,

```math
\mathbb E e^{\lambda P_\mu^\kappa}
\le \exp\!\left(\bigl[\lambda(1-\kappa)+\lambda\kappa e^{\lambda\kappa}\bigr]\mu^\kappa\right).
```

Choose $`\mu=c\ell^{1/\kappa}`$ with $`c`$ small enough that the exponential on the right is at most $`e^\ell`$. The excess moments are then $`O(\delta)`$, below the available $`B-1`$. Since $`\mu/\ell\to\infty`$, the negative midpoint condition holds. This gives the stated stretched-exponential lower bound.

At $`\kappa=1`$, the required lower bound is $`\Omega(\ell)`$ even when the promise permits very little weight above vacuum. Choose any fixed $`p\in(0,1/2)`$ with $`1+p(e^\lambda-1)\lt B`$ and put $`c=\sqrt{p(1-2p)}`$. On the span of $`|0\rangle,|1\rangle`$, use the null with diagonal $`(1-p,p)`$ and real off-diagonal $`c`$. Its displaced parity is

```math
f_0(\alpha)=e^{-2|\alpha|^2}\left(1-2p+4p|\alpha|^2+4c\,\mathrm{Re}\,\alpha\right)
=4p e^{-2|\alpha|^2}|\alpha-\alpha_0|^2,
\qquad \alpha_0=-\frac{c}{2p}.
```

Its determinant is $`p^2\gt0`$. Increase the off-diagonal entry by $`\delta e^{2|\alpha_0|^2}/(4|\alpha_0|)`$. For sufficiently small $`\delta`$ the perturbed state is positive, has the same photon promise, and has parity exactly $`-\delta`$ at $`\alpha_0`$. The qubit fidelity formula has zero first derivative at equality and a bounded second derivative in a neighborhood of this full-rank null. Its deficit is $`O(\delta^2)`$. Loss cannot decrease fidelity, so the test still needs $`\Omega(\delta^{-2})`$ copies.

## A quadrature tail bound from photon number

Let $`P_K`$ project onto photon numbers $`0,\ldots,K`$ and $`X=(a+a^\dagger)/\sqrt2`$. For $`t\ge0`$, normal ordering on this finite Fock sector gives

```math
\|P_K e^{tX}P_K\|
=e^{t^2/4}\|e^{t a/\sqrt2}P_K\|^2
\le \exp(t^2/4+t\sqrt{2K}).
```

Indeed $`a`$ preserves the sector with norm $`\sqrt K`$ there. The normal-ordered identity is a quadratic-form statement on the images of $`P_K`$, where each matrix element is finite. A spectral Chernoff bound, optimized over $`t`$, now gives for $`r\ge\sqrt{2K}`$

```math
\|P_K\mathbf1_{\{X\ge r\}}P_K\|\le\exp[-(r-\sqrt{2K})^2].
```

Phase rotation preserves $`P_K`$, so the bound also holds for either quadrature tail in any direction. A Weyl displacement $`D(\xi)`$ translates the quadrature along $`\xi`$ by $`\sqrt2|\xi|`$. Split a matrix element between two unit vectors in $`P_K`$ at the midpoint of the translation. In the upper half, the original bra has norm at most the square root of the tail bound. In the lower half, the translated ket has the same bound. For $`|\xi|\ge 4\sqrt K`$ this yields

```math
\|P_K D(\xi)P_K\|
\le 2\exp\!\left[-\tfrac12\left(\frac{|\xi|}{\sqrt2}-\sqrt{2K}\right)^2\right]
\le 2e^{-|\xi|^2/16}.
```

## Recovering the parity function from received copies

Use the promise to choose $`K`$ with $`\mathrm{Tr}[(I-P_K)\rho]\le (\delta/C)^2`$ for a fixed large constant $`C`$. For the power moment it suffices to take $`K=O(\delta^{-2/s})`$. For the exponential score take $`K=O(\ell^{1/\kappa})`$. Put $`\rho_K=P_K\rho P_K`$, a subnormalized state used only in the proof. Projecting a purification gives $`\|\rho-\rho_K\|_1\le2\delta/C`$. This bounds the error of every parity expectation, even when the original state has no finite first moment.

Take a smooth radial frequency cutoff $`\psi`$ valued in $`[0,1]`$, equal to one on the disk of radius $`1/2`$ and zero outside radius one. Write $`\mathcal K_T`$ for the spatial kernel with Fourier multiplier $`\psi(\xi/T)`$ in the [global proof's convention](global-negativity.md#a-bounded-quadrature-estimate-on-a-finite-grid). The kernel is Schwartz and $`\|\mathcal K_T\|_1=\|\mathcal K_1\|_1`$. For $`T\ge8\sqrt K`$, Weyl inversion and the compressed-displacement bound give

```math
\|\mathcal K_T*f_{\rho_K}-f_{\rho_K}\|_\infty
\le \frac{1}{2\pi}\int_{|\xi|\ge T/2}2e^{-|\xi|^2/16}\,d^2\xi
=16e^{-T^2/64}.
```

Choosing $`T^2=O(K+\ell)`$ large enough, and then using $`\|\mathcal K_T\|_1`$ for the part of the state above the cutoff, gives $`\|\mathcal K_T*f_\rho-f_\rho\|_\infty\le\delta/8`$. The receiver does not implement $`P_K`$. Its frequency taper acts only on the classical quadrature estimator.

Displaced parity swaps the two quadrature halfspaces at $`\sqrt2|\alpha|`$. The same quadrature tail bound implies $`|f_{\rho_K}(\alpha)|\le2e^{-(|\alpha|-\sqrt K)^2}`$ for $`|\alpha|\ge\sqrt K`$. Every input fringe of depth $`\delta`$ therefore lies in the disk of radius $`R=\sqrt K+\sqrt{\log(32/\delta)}`$ for sufficiently large $`C`$. Displacement covariance gives the [Lipschitz constant](global-negativity.md#energy-localizes-the-search-and-controls-smoothing) $`L_K=2\sqrt{2(2K+1)}`$ for $`f_{\rho_K}`$. A net of spacing at most $`\delta/(8L_K)`$ over this disk has $`J=O(1+R^2L_K^2/\delta^2)`$ points and contains a point with $`f_\rho\le-3\delta/4`$ whenever the alternative holds. The two trace-norm errors incurred between the true and truncated parity at nearby points are absorbed by choosing $`C\ge32`$.

One copy of $`\mathcal L_\eta(\rho)`$ supplies a sample of the same [compensated quadrature score](global-negativity.md#a-bounded-quadrature-estimate-on-a-finite-grid), with the new flat cutoff. Sample one frequency $`\xi`$ uniformly in the disk of radius $`T`$ and measure the quadrature at angle $`\arg\xi-\pi/2`$. The score updates every grid point and is bounded in magnitude by $`B_T=(T^2/2)e^{\nu T^2/(2\eta)}`$. For $`O(B_T^2\delta^{-2}\log(6J))`$ copies, Hoeffding's inequality gives uniform sampling error at most $`\delta/8`$ with probability at least $`2/3`$. Declare negativity when any estimate is at most $`-\delta/2`$. On the good event the null has no such point, the alternative has at least one, and any reported point has parity at most $`-\delta/4`$.

The log copy budget is $`O(\ell+\log(1+T)+\log\log(6J)+\nu T^2/\eta)`$. Both cutoff choices make the logarithmic terms $`O(\ell)`$. Using $`\eta\ge\eta_0`$ and $`T^2=O(K+\ell)`$ proves the two upper bounds, including when loss decreases with accuracy.

The quadrature outcome can be digitized when the measurement phase and transmissivity are known. If each retained outcome is rounded by at most $`\Delta`$, the score error is at most $`B_T\sqrt{2/\eta_0}T\Delta`$. Assign score zero outside the retained range and choose that range to bound the clipping probability by $`O(\delta/B_T)`$. Such a finite range follows from a second proof cutoff on the received state and the quadrature tail bound. The received state satisfies the same increasing photon-moment promise because pure loss binomially thins its photon-number probabilities. Taking $`\Delta=O(\delta/(B_T T))`$ with suitably small constants preserves the copy order. This accounts for outcome rounding and clipping. It assumes the optical phase and attenuation calibration of the test model.

## Relation to the prescribed-origin result

For an integer moment $`s`$, the [prescribed-origin law](tail-promises.md#1-classes-and-statements) has loss term $`\nu\delta^{-1/s}`$ under its stated energy conditions. A displaced parity test can read a coherent cross term proportional to the square root of the lobe probability. This lets a much rarer and more distant lobe realize the same contrast. The large loss term persists even if the distant midpoint is disclosed. The receiver's grid charges only logarithmic overhead in the copy count.
