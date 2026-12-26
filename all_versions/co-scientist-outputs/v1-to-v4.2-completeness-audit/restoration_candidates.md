# Restoration candidates — no manuscript edits made

These are proposed documentary repairs, not new scientific results. Author and Framework Developer: David E. Blackwell. Keep current theorem statuses, source credits and Academia Co-scientist assistance disclosure.

## A. Main-line priority: restore the explicit Gibbs-gap identity

**Source:** content/equation ledger U0695, v2.0–v2.3 §10.3. **Suggested destination:** v4.2 §6.7, following the fixed-reference preservation discussion.

> For fixed K and σ, a differentiable full-rank trajectory satisfying ρ̇=ℒ_J[ρ], and an interior fixed-energy Gibbs projection ρ_*(φ), define Δ=D(ρ‖ρ_*). Then
>
> $$
> \dot\Delta=\operatorname{Tr}\{\mathcal L_J[\rho](\log\rho-\log\rho_*)\}.
> $$
>
> This identity does not by itself fix the sign of Δ̇. Any contraction or family-preservation conclusion requires the corresponding additional hypotheses. Moving K or reference protocols require additional terms.

The matched-energy and trace constraints cancel the derivative of the projection in this fixed-reference identity. Do not rewrite it as unconditional entropy monotonicity or a full state-reduction certificate.

## B. Main-line priority: restore the three-level affine-chart example

**Source:** U0681, v2.0–v2.3 §10.1. **Suggested destination:** immediately after v4.2 §6.2, or a short explanatory subsection before observable closure.

Use a positive Gibbs reference p=diag σ for K=diag(0,1,2), with μ=Σp_i k_i and v=Σp_i(k_i−μ)²>0. Let n_i=p_i(k_i−μ)/√v and

$$
e=\operatorname{diag}(1,-2,1)/C,
\qquad C^2=1/p_0+4/p_1+1/p_2.
$$

On the local positive affine chart ρ=diag p+φ diag n+ξe,

$$
\left.\partial_\xi D(\rho\Vert\sigma)\right|_{\xi=0}
=-\frac{\phi^2}{vC}+O(\phi^3).
$$

Here Tr e=Tr(Ke)=0 and reference Fisher orthogonality holds, but the finite-φ transverse derivative is nonzero. Hence an affine line generally is not the fixed-energy entropy minimizer. The Gibbs projection avoids this defect.

**Scope safeguard:** this is a local expansion in a full-rank positive domain, not a global affine-family theorem. Keep φ normalized consistently with the current modular-energy coordinate.

## C. Optional antecedent interface: covariance propagation

**Source:** synthesis v1.1 Eq. B5, U2162. **Suggested destination:** measurement/feature interface in Chapter 2, not the operator-covariance optimization theorem of Chapter 12.

For a declared differentiable feature map and sufficiently small input uncertainties, the first-order delta-method approximations are

$$
\Sigma_F\simeq J_F\Sigma_UJ_F^T,
\qquad
\operatorname{Var}(\ell)\simeq(\nabla_U\ell)^T\Sigma_U\nabla_U\ell.
$$

Specify the input covariance, linearization point and correlation assumptions. Do not present these as exact finite-error propagation identities or as empirical evidence that different modules share physical dynamics.

## D. Historical alternatives requiring an explicit editorial choice

1. **U2156, optional T_Q,geo integral:** the antecedent fully substituted a calibrated geometric statistic into the QSTF functional. Current §2.3 keeps S_geo and refuses automatic identification with measured residuals. If restored, label it an inactive optional construction requiring its own scale/map/calibration; do not replace the active variance-only pulsar endpoint or create a new registered test.
2. **U2175, generalized lapse family:** an optional positive monotone calibration N_O²=𝒩_O(f), 𝒩_O(1)=1, 𝒩′_O>0, was wider than the identity working choice now printed in K.1. If restored, distinguish the optional family from the chosen identity and from any derived field equation.
3. **U2054, semidiscrete ODE:** M ḟ=−Hf+b is not separately displayed in current G.3, although the matrix construction and backward-Euler update remain. A short explicit display is a readability restoration, not new numerical verification.
4. **U2191, full radial host action:** its kinetic/potential specification survives in prose and static reduction. Reprinting the full display is optional; retain fixed-background, lapse-variation and second-order-versus-gradient-flow distinctions.
5. **U0248, v1.0 artifact map:** preserve as a historical appendix/cross-reference only if a literal documentary superset is desired. Do not present old paths/counts as the current execution specification.

## Do not restore

- Obsolete pending/multi-author narrative in place of sole-author/framework-developer attribution.
- Stale terminal coefficients as current terminal fields.
- Unnormalized dimensional-span metric notation without the corrected dimensionless coordinate.
- Earlier rejected unconditional entropy/minimum-energy/physical-bridge claims.
- An inactive historical pulsar endpoint as an additional active endpoint.
- A declaration that all antecedent prose has already passed a clause-by-clause preservation audit.

No restoration has been applied; v4.2 and all historical drafts remain unchanged.
