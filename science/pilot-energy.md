# How many calibration photons make negativity testable?

[Overview](../README.md) · [Starting result](calibration.md) · [Finite check](../verification/check_pilot_energy.py)

Use the [global negativity test](calibration.md) with fixed mean source energy cap E > 0, depth δ tending to zero and unknown transmissivity in [1−u,1]. Suppose u ≤ 1−η₀ for a fixed η₀ > 0. Let

    w = δ² log(1/δ)/(2E).

For fixed κ > 0 and u ≥ (1+κ)w the least calibration photon budget is Θ(u/w²). Count the expected total photons sent through the same pure-loss channel on separate pilot calls, bounded in every world. Allow arbitrary adaptive pilot states, idlers, joint processing with received source copies and any finite number of calls. No environmental outputs or access to the source before loss are supplied. Each decision error is at most 1/3.

## An attainable allocation

Send a known number M of single photons and count misses. The empirical loss variance is at most u/M. With M = ceiling(Cu/w²) the absolute error is at most η₀ w/8 with probability at least 11/12 by Chebyshev for large C. Intersect the resulting confidence interval with [0,u], allowing an arbitrary verdict on an empty intersection. On coverage the relative transmission width is at most w/4. This is on the identifiable side of the [calibration theorem](calibration.md) by more than a fixed additive margin in its scaled parameter. Use its interval test on independent source copies and amplify to error at most 1/6 by a fixed number of independent repetitions. There are finitely many pilot records. The source log copy budget is O(log(1/δ)+u/δ²), and the worst calibrated endpoint already requires that order.

## A channel comparison that includes feedback

Choose η₁ = 1−u and η₂ = η₁/(1−v) with v = (1+κ/2)w. These lie in the interval. The [masking construction](calibration.md) supplies two opposite source promises producing the **same received state** at these two efficiencies. Source calls can therefore be represented by the same preparations. Only the calibration channel differs.

Write ηᵢ = cos² θᵢ with angles in [0,π/2]. Their separation Δ is O(w/√u) since their loss probabilities differ by O(w), transmission is bounded below and both loss probabilities are at least a constant times u. Purify the adaptive strategy, keeping inaccessible loss outputs for comparison. The two vacuum beam-splitter isometries have cross product cos(Δ)^N on a pilot mode of number operator N. This follows by the binomial theorem on each number state. Different total numbers are orthogonal.

At any call, if the two pre-query purifications are x,y, their overlap changes in magnitude by at most the absolute value of the matrix element of I−cos(Δ)^N between x and y. By positivity and Cauchy–Schwarz this is at most

    (1−cos Δ) √(E₁ E₂),

where Eᵢ is that call's mean input photon number in world i. This uses 1−z^j ≤ j(1−z) for z in [0,1]. Control and common state preparations preserve the purified inner product. Sum over calls and apply Cauchy–Schwarz again. With budget M, final overlap has modulus at least 1−M(1−cos Δ). Stopped branches may be padded with vacuum. An error of at most one third in each world requires trace distance at least one third, so the overlap bound forces M = Ω(u/w²).

The statement concerns calibration photons. It neither prices the source as a pilot nor settles the narrow transition when u/w tends to one.
