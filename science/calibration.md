# How accurately must the loss be known?

A negative interference fringe can lie far from the origin. A small change in transmission can then suppress the fringe enough for a second, very weak source component to cover it. Two sources with opposite answers to the certification question can produce **the same received density operator**. The threshold below quantifies the required calibration and the cost of a test on its identifiable side.

## Experiment and theorem

Use the [global certification experiment](global-negativity.md) with mean source photon number at most $`E\gt0`$. The mode may be in a mixed state. In the convention $`W_\rho=2f_\rho/\pi`$, the two promises are

```math
\begin{aligned}
H_0&:\quad f_\rho(\alpha)\ge0\quad\text{for all }\alpha,\\
H_1&:\quad f_\rho(\alpha)\le-\delta\quad\text{for some }\alpha.
\end{aligned}
```

The receiver gets independent copies of $`\mathcal L_\eta(\rho)`$. The **same unknown** transmissivity applies to every copy. Its interval $`[\eta_-,\eta_+]\subseteq[\eta_0,1]`$ is supplied, with fixed $`\eta_0\gt0`$. There are no calibration data, source-side controls or loss records. The two promises may have different true efficiencies. We charge all copies and allow joint measurements. This is a decision problem with both errors at most $`1/3`$.

Write

```math
w=1-\eta_-/\eta_+,\qquad L=\log(1/\delta),\qquad
K=\frac{2Ew}{\delta^2},
```

with natural logarithms. Define $`w_c`$ as the smallest relative width among all positive transmissivity intervals that allows identical received states under the two promises. The lower cutoff on transmission restricts which widths an experiment can realize. In particular, a singleton interval has zero width. For fixed $`E`$ and small $`\delta`$, overlap depends on the efficiency interval only through its relative width.

**Calibration theorem.** As $`\delta\to0`$,

```math
\frac{2Ew_c}{\delta^2}=L+\log L+1+o(1).
```

For every fixed $`\epsilon\gt0`$, the following hold uniformly for sufficiently small $`\delta`$.

* If $`K\ge L+\log L+1+\epsilon`$, no number of copies suffices.
* If $`K\le L+\log L+1-\epsilon`$, the optimal copy budget satisfies

```math
\log N=\Theta_{E,\eta_0,\epsilon}
\left(L+\frac{1-\eta_-}{\delta^2}\right).
```

Thus on the stated lower side, the order of the logarithm of the cost is the calibrated one at the worst allowed transmission. The margin in the theorem is **additive in $`K`$**. The proof leaves the copy cost inside the shrinking transition region open. It makes no claim of a source-location estimate at unknown efficiency.

### Reduction to residual attenuation

Write $`q=\eta/\eta_+`$ and $`\sigma=\mathcal L_q(\rho)`$. Then $`1-w\le q\le1`$ and the measured state is $`\mathcal L_{\eta_+}(\sigma)`$. The common outer channel is injective because its characteristic-function multiplier is a nonzero Gaussian and its argument rescaling is invertible. Pure loss preserves global Wigner positivity by Gaussian smoothing and contracts mean photon number.

Consequently the two families overlap exactly when **some alternative becomes globally Wigner positive under $`\mathcal L_{1-w}`$**. Indeed, equal outputs imply equal residual states, so the alternative is already positive after its residual attenuation and remains so after any additional loss. Conversely, use the alternative at $`\eta_-`$ and its attenuated version as the null at $`\eta_+`$. The semigroup law gives identical outputs.

This defines a monotone overlap condition. The energy ball is trace-norm compact by finite Fock truncation with uniformly small discarded weight. The infimum of displaced parity changes by at most the trace norm of a state difference. A negative infimum is attained by the [energy localization bound](global-negativity.md#energy-localizes-the-search-and-controls-smoothing) and continuity. Loss is continuous in both state and transmissivity by finite Fock approximation and trace-norm contraction. Thus the overlap condition is closed, and the construction below shows it is nonempty for small $`\delta`$. At every strictly smaller width, the two compact disjoint output sets admit a finite test. For each pair of states choose a distinguishing bounded effect. By continuity and compactness finitely many of these effects suffice to separate their expectation vectors by a positive distance. Estimating these expectations on separate copies gives a finite test. We will obtain a quantitative bound on the lower side of the stated margin.

## A pair giving identical output states

Put $`y=1-1/L`$ and choose the real coherent displacement $`b\gt0`$ and amplitudes

```math
b^2=\frac{4Ey}{\delta^2},\qquad
s=\frac{\delta(1+3\delta)}{2},\qquad h=\sqrt{1-s^2}.
```

Set $`\gamma=e^{-b^2/2}`$, $`Z=1-2sh\gamma`$ and prepare

```math
\begin{aligned}
|\psi\rangle&=(h|0\rangle-s|b\rangle)/\sqrt Z,\\
\rho&=(1-m)|\psi\rangle\langle\psi|
       +m|b/2\rangle\langle b/2|.
\end{aligned}
```

The last term is an incoherently added coherent state at the midpoint. The superposition has mean $`s^2 b^2/Z`$. Spending the remaining energy on the midpoint gives

```math
m=\frac{E-s^2 b^2/Z}{b^2/4-s^2 b^2/Z}
=\delta^2\left(\frac{1-y}{y}+O(\delta)\right).
```

This lies strictly between zero and one for small $`\delta`$. Reflection about the midpoint exchanges the two outer lobes, so

```math
f_\rho(b/2)=(1-m)(\gamma-2sh)/Z+m
=-\delta-3\delta^2+o(\delta^2).
```

After residual attenuation $`q=1-w`$, the absolute interference contribution at any point $`z`$ is bounded by

```math
(1-m)\frac{2sh}{Z}e^{-wb^2/2}
\exp(-2|z-\sqrt q\,b/2|^2).
```

Indeed the lost coherent states have overlap $`e^{-wb^2/2}`$. Reflection of the received vacuum gives a coherent state at $`2z`$, whose overlap in magnitude with the other received lobe is the last Gaussian. The midpoint component contributes exactly $`m`$ times that same Gaussian everywhere. The two diagonal lobes are positive. The ratio of the interference bound to the midpoint term is

```math
(1+o(1))\,e^{L-Ky}\frac{y}{1-y}
\le e^{-\epsilon+o(1)}
```

when $`K\ge L+\log L+1+\epsilon`$. This proves global positivity after attenuation and hence exact overlap. The small mixed component is essential. A [pure non-Gaussian state](../references/RELATED_WORK.md#efficiency-uncertainty-and-the-role-of-mixing) would retain some negativity at these small losses.

## How much energy can hide a fringe?

Take any witness of $`H_1`$ and rotate the coordinates so its position is $`r\ge0`$ real. Write $`X,P`$ for the quadratures with $`[X,P]=i`$ and $`2\hat n=X^2+P^2-1`$. Reflection about $`r`$ acts on the position wavefunction by $`z\mapsto2x-z`$, with $`x=\sqrt2 r`$. Use a purification with vector-valued wavefunction $`\Psi(z)`$. Its squared norm integrates to one and its derivative has norm $`\|P\Psi\|\le\sqrt{2E+1}`$.

For large $`x`$ put $`A=x^{2/3}`$. The probability outside $`[-A,A]`$ is $`O_E(A^{-2})`$. We will need a sharper bound on the weighted tail that removes the vacuum contribution. Choose a ramp $`V`$ equal to zero below $`A/2`$ and one above $`A`$, with slope at most $`2/A`$. Then

```math
\begin{aligned}
\int_A^\infty z^2\|\Psi(z)\|^2\,dz
&\le\|XV\Psi\|^2\\
&\le2\|aV\Psi\|^2+\|V\Psi\|^2\\
&\le2E+O_E(1/A).
\end{aligned}
```

Here $`a=(X+iP)/\sqrt2`$, $`[a,V]=V'/\sqrt2`$ and $`\|a\Psi\|^2\le E`$. The bound $`\|V\Psi\|^2=O_E(A^{-2})`$ follows from the ordinary second moment.

Split the wavefunction at $`|z|=A`$. Reflection takes the inner part outside its support. The overlap of the outer part with its own reflection is at most its squared norm. The two cross terms therefore give

```math
\begin{aligned}
\delta\le |f_\rho(r)|
&\le 2\sqrt{\Pr(X\ge2x-A)}+O_E(A^{-2})\\
&\le\frac{\sqrt E}{r}+O_E(r^{-4/3}).
\end{aligned}
```

Define $`y=r^2\delta^2/E`$ for this witness. It follows that $`y\le1+O_E(\delta^{1/3})`$, using the bound only for $`r`$ comparable to or larger than $`\sqrt E/\delta`$.

When $`y\to1`$, a fringe already commits almost all the energy to the far tail. The region $`z\ge2x-A`$ uses at least $`(2x-A)^2(\delta-O_E(A^{-2}))^2/4`$ of the weighted integral. Subtracting it leaves

```math
\int_A^{2x-A} z^2\|\Psi(z)\|^2\,dz
\le 2E(1-y)+O_E(\delta^{1/3}).
```

This bound limits how much positive background can cover the fringe. Keeping the factor $`1-y`$ will give the second term $`\log L`$ in the threshold.

## A fringe that survives residual loss

We now prove a uniform bound suited to a finite receiver. Take a nonnegative radial Schwartz probability density $`H`$ on phase space with Fourier transform supported in the unit disk, using the [global proof's Fourier convention](global-negativity.md#a-bounded-quadrature-estimate-on-a-finite-grid). One choice is the normalized squared modulus of the inverse transform of a nonzero smooth radial function supported in the half-unit disk. Its transform is supported in the difference of the two half-unit disks.

Set $`H_T(z)=T^2 H(Tz)`$, $`T=C/\delta`$ and $`z_0=\sqrt q\,r`$. For a sufficiently large fixed $`C=C(E,\epsilon,H)`$ there exists $`c\gt0`$ depending only on those same parameters such that

```math
(H_T*f_\sigma)(z_0)\le-c\,\delta^2/L
\qquad\text{if } K\le L+\log L+1-\epsilon.
```

The proof uses only a neighborhood $`|z-z_0|\le\sqrt\delta`$. The complementary kernel mass is $`O(\delta^j)`$ for each fixed $`j`$, and parity is bounded by one. Put $`\beta=z/\sqrt q`$ and $`K'=2E(1-q)/\delta^2\le K`$. The [global Lipschitz bound](global-negativity.md#energy-localizes-the-search-and-controls-smoothing) gives

```math
f_\rho(\beta)\le-\delta+
2\sqrt{2(2E+1)}\,|z-z_0|/\sqrt q.
```

The linear error averages to $`O_{E,H}(\delta/C)`$ against the kernel. In particular, we will average the signed fringe with this error bound. The entire neighborhood need not have one sign.

### Loss away from the limiting radius

For any fixed input location $`\beta`$, track

```math
F(t)=f_{\mathcal L_{e^{-t}}(\rho)}(e^{-t/2}\beta).
```

In coordinates rotated to make $`\beta`$ real and nonnegative, denote by $`R`$ the current reflection about $`x_t=\sqrt2 e^{-t/2}|\beta|`$. Differentiating the number generating function of the displaced input gives $`F'=-2\langle\hat n_{\mathrm{disp}}R\rangle`$, with expectation in the current state and $`2\hat n_{\mathrm{disp}}=(X-x_t)^2+P^2-1`$. Indeed the parity of a thinned number state of occupation $`j`$ is $`(1-2e^{-t})^j`$, and differentiation is dominated by twice the finite displaced mean. The identities $`XRX=(2x_t-X)XR`$ and $`PRP=-P^2 R`$ give

```math
F'=(1-2e^{-t}|\beta|^2)F
+\langle XRX+PRP\rangle.
```

These quadratic forms extend from smooth states by finite-energy approximation. The last term has magnitude at most $`2E+1`$. Integrating up to $`t=-\log q`$, where $`q\to1`$, yields

```math
f_\sigma(z)=q^{-1}e^{-2(1-q)|\beta|^2} f_\rho(\beta)
+O_E(1-q).
```

The integrating factor from any intermediate time to the end is bounded by $`1/q`$, so the error is uniform in location. On our neighborhood the exponential equals $`e^{-K'y}(1+o(1))`$ uniformly, since $`r=O_E(1/\delta)`$ and $`1-q=O_E(\delta^2L)`$. For averaging, apply the lower bound on this factor to the negative constant in the Lipschitz inequality and the upper bound to the positive error. This gives an upper bound on the smoothed parity of

```math
-\delta e^{-K'y}\bigl(1-O_{E,H}(1/C)-o(1)\bigr)
+O_E(\delta^2 L).
```

Whenever $`K'y\le(1-\gamma)L`$ for any fixed $`\gamma\gt0`$, the first term dominates for large enough $`C`$. This already proves the survival bound below any fixed fractional margin in the leading threshold.

### Separating the interference from the background

It remains to analyze sequences with $`y\to1`$ and $`K'/L\to1`$. Put $`\tau=(1-q)/q`$ and $`\lambda=\tau x^2=K'y+o(1)`$. Here $`\lambda\sim L`$ and $`x`$ is of order $`1/\delta`$. Use the original axes fixed by the witness and write $`\beta=(x'+ip')/\sqrt2`$. Both $`|x'-x|`$ and $`|p'|`$ are $`O(\sqrt\delta)`$.

By displacement covariance and number thinning, the observable acting on the input is $`D(\beta)(1-2q)^{\hat n}D(\beta)^\dagger`$. In position space this gives

```math
\begin{aligned}
f_\sigma(z)&=q^{-1}\mathbb E_u\int_{\mathbb R} J(u,d)e^{-\tau d^2}\,dd,\\
J(u,d)&=\langle\Psi(x'+u+d),\Psi(x'+u-d)\rangle
e^{2ip'd},\\
u&\sim\mathcal N(0,\tau/2).
\end{aligned}
```

To check the normalization, use Mehler's formula for normalized oscillator eigenfunctions with parameter $`v=1-2q`$. The exponent of the kernel at arguments $`u\pm d`$ is

```math
-\frac{1-v}{1+v}u^2-\frac{1+v}{1-v}d^2
=-u^2/\tau-\tau d^2.
```

The prefactor $`1/\sqrt{\pi(1-v^2)}`$ and Jacobian two produce $`1/q`$ times the Gaussian density of $`u`$. Displacement translates both arguments and contributes the displayed phase. One can verify Mehler's formula directly. For $`|v|\lt1`$ write the proposed kernel at general arguments $`a,b`$ as

```math
M_v(a,b)=\frac{1}{\sqrt{\pi(1-v^2)}}\,
\exp\left(-\frac{(1+v^2)(a^2+b^2)-4vab}{2(1-v^2)}\right).
```

For the Hermite generating function with its oscillator weight $`G(b,t)=e^{-b^2/2+2bt-t^2}`$, completing the square gives $`\int M_v(a,b)G(b,t)\,db=G(a,vt)`$. Comparing powers of $`t`$ gives the eigenvalue $`v^j`$ on each Hermite function of degree $`j`$. Completeness then identifies the kernel on square-integrable wavefunctions.

For each $`u`$, Cauchy–Schwarz gives $`\int |J(u,d)|\,dd\le1`$. We can therefore restrict to $`|u|\le x^{-1/2}`$ with a superpolynomially small error, because $`\tau`$ is of order $`\delta^2 L`$.

Split the integral according to $`|d|\ge x-4A`$ or $`|d|\lt x-4A`$. The estimates are uniform over the allowed neighborhood and all retained shifts $`u`$.

**Outer part**

The integral over $`|d|\ge x-4A`$ equals

```math
e^{-\lambda}\bigl[f_\rho(\beta)+o(\delta)\bigr].
```

Three estimates control the Gaussian and translation errors.

1. For $`|d|\gt x+4A`$ both arguments have magnitude above $`A`$. Cauchy–Schwarz bounds the unweighted absolute integral there by $`O_E(A^{-2})`$, and the Gaussian is at most $`e^{-\lambda}`$.
2. On the intervening strip, one argument is at least $`2x-5A`$. The unweighted absolute integral is $`O_E(1/x)`$ by the second-moment tail and Cauchy–Schwarz on each half. The Gaussian is $`e^{-\lambda}(1+O(\lambda A/x))`$. Replacing it by $`e^{-\lambda}`$ thus costs $`e^{-\lambda}o(\delta)`$. After replacement extend the unweighted integral to all $`d`$. The added middle has both arguments above $`A`$, so again its absolute integral is $`O_E(A^{-2})=o(\delta)`$.
3. To remove $`u`$ on $`d\ge0`$, use the new variable $`d'=d+u`$. This holds the higher argument fixed while shifting the other by $`2u`$. Translation changes the lower wavefunction by at most $`2|u|\|P\Psi\|`$ in norm, paired with a higher factor of norm $`O_E(1/x)`$. The phase factor changes by at most $`2|p'u|`$ against the same tail bound. The boundary interval between zero and $`u`$ costs $`O_E(A^{-2})`$, since both arguments are above $`A`$. Complex conjugation gives the other half. The resulting integral $`\int J(0,d)\,dd`$ is precisely the input displaced parity at $`\beta`$.

**Middle part**

Write $`z_1=x'+u+d`$ and $`z_2=x'+u-d`$. Both lie in $`[2A,2x-2A]`$. Uniformly in this region,

```math
\frac{e^{-\tau d^2}}{z_1z_2}
\le \frac{1+o(1)}{x^2}.
```

Indeed, the logarithm of the left side is convex in $`d^2`$ since $`z_1 z_2=(x'+u)^2-d^2`$. At zero the ratio times $`x^2`$ tends to one. At the far endpoint it is $`O((x/A)\exp(-\lambda+O(\lambda A/x)))=o(1)`$. Applying Cauchy–Schwarz to $`z_1\Psi(z_1)`$ and $`z_2\Psi(z_2)`$, each integrated with unit absolute Jacobian, and using the [remaining energy bound](#how-much-energy-can-hide-a-fringe), the middle contributes at most

```math
\begin{aligned}
&\frac{1+o(1)}{x^2}\left(2E(1-y)+O_E(\delta^{1/3})\right)\\
&\quad=(1+o(1))\delta^2\left(\frac{1-y}{y}+O_E(\delta^{1/3})\right)
\end{aligned}
```

in absolute value. The bound used the high tail forced by the original witness. It applies at neighboring points in the same fixed coordinate system.

### Optimizing the remaining energy

Integrate the outer estimate against the positive kernel. Including the factor $`1/q=1+o(1)`$, the result is at most $`-\delta e^{-\lambda}(1-O_{E,H}(1/C)-o(1))`$ by the Lipschitz bound. Divide the middle bound by $`\delta e^{-\lambda}`$. Its ratio is at most

```math
\begin{aligned}
&(1+o(1))e^{K'-L}
\left(\frac{(1-y)e^{-K'(1-y)}}{y}+O_E(\delta^{1/3})\right)\\
&\qquad\le (1+o(1))\frac{e^{K'-L}}{e K'}+o(1)
\le e^{-\epsilon}+o(1).
\end{aligned}
```

Here $`y\le1+O_E(\delta^{1/3})`$ controls the error even for $`y\gt1`$. We used $`\max_{a\in\mathbb R}a e^{-K'a}=1/(eK')`$ and $`K'\le L+\log L+1-\epsilon`$. This optimization explains the choice $`1-y=1/L`$ in the matching example.

For example, let $`M_H=\int |z|H(z)\,d^2z`$ and choose $`C\gt 16\sqrt{2(2E+1)} M_H/(1-e^{-\epsilon})`$. The averaged Lipschitz error after division by the fringe scale is then less than a quarter of the available fractional margin for small $`\delta`$. Since $`\delta e^{-\lambda}\ge(e^{\epsilon-1}+o(1))\delta^2/L`$, this proves the stated negative depth. For uniformity, any sequence of counterexamples has a subsequence where $`y`$ and $`K'/L`$ converge to values in $`[0,1]`$. If either limit is below one, the first propagation estimate applies. If both equal one, the split just proved gives a uniform positive lower bound on depth in units of $`\delta^2/L`$. This excludes every such sequence. One may use $`c=(1-e^{-\epsilon})e^{\epsilon-1}/4`$ for sufficiently small $`\delta`$.

## From survival to a finite experiment

On the null the smoothed residual parity is everywhere nonnegative. On the alternative, a grid of spacing $`\delta^3`$ over the localization disk of radius $`2\sqrt{2E+1}/\delta`$, extended by one mesh step, contains a point with smoothed parity at most $`-3c\delta^2/(4L)`$ for sufficiently small $`\delta`$. Indeed residual attenuation decreases energy and positive normalized smoothing preserves the global Lipschitz bound. The grid has $`J=O_E(\delta^{-8})`$ points.

Use the [bounded quadrature sampler](global-negativity.md#a-bounded-quadrature-estimate-on-a-finite-grid) at the known outer transmissivity $`\eta_+`$, replacing the frequency cutoff by the transform of $`H`$ at the rescaled frequency. Its absolute value is at most one by normalization. Each copy estimates all grid points simultaneously with each contribution bounded by

```math
B=\frac{T^2}{2}
\exp\left(\frac{(1-\eta_+)T^2}{2\eta_+}\right).
```

With $`a_0=c\delta^2/(4L)`$, take at least $`2 B^2 a_0^{-2}\log(6J)`$ copies. Hoeffding's inequality and a union bound put every entry within $`a_0`$ of its expectation with probability at least $`2/3`$. Declare the alternative if any entry lies below $`-3a_0/2`$. This yields the claimed upper order. For the converse choose $`\eta=\eta_-`$ under both hypotheses and use the [calibrated coherent-state pair](global-negativity.md#an-asymmetric-coherent-superposition-gives-the-lower-bound). Its lower bound applies to any joint output measurement. Constants and the onset of the asymptotic guarantee can depend on the margin. Quadrature precision and arithmetic cost are separate resources.

## Comparison with the origin

With the same global null and a prescribed negative origin, at fixed $`E\gt1/2`$ the critical relative width is of order $`\delta`$. Residual loss changes origin parity by at most $`2Ew`$ by the [photon deletion bound](interpretation.md#two-useful-loss-scales). For $`w\le\delta/(4E)`$ at least half the depth survives, so the [calibrated origin estimator](recovery.md) applies at $`\eta_+`$ to the residual state. Conversely, a vacuum and one-photon mixture with one-photon probability $`(1+\delta)/2`$ has the required negative parity. At $`q=1/(1+\delta)`$ its one-photon probability becomes one half, giving globally nonnegative parity $`2|z|^2e^{-2|z|^2}`$. This produces overlap already at $`w=\delta/(1+\delta)`$.

The far-away fringes permitted by a mean bound on the original mode explain why a global test demands tighter calibration. A mean bound imposed after displacement describes a different class. See the [comparison with single-point testing](../references/RELATED_WORK.md#efficiency-uncertainty-and-the-role-of-mixing) and the [finite checks](../verification/README.md#calibration-and-interference).

## How many calibration photons make negativity testable?

With unknown loss in [0,u], once u exceeds the masking threshold by a fixed factor, the least total calibration energy is of order u divided by the squared threshold, even for adaptive entangled pilots and unlimited source copies. See the [derivation and assumptions](pilot-energy.md).
