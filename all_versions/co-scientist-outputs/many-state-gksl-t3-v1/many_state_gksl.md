# Many-state T3: first GKSL generator test

**18 November 2026 · v1 · General identities and explicit three-level classification**

## Result in brief

The proposed family can now be tested, but it has a source-coupling omission: **if the transition rates are fixed, a diagonal matter Hamiltonian cannot excite the selected modular-energy population coordinate**. Its matter susceptibility is exactly zero for fixed initial state and reference. The coefficients m_n do not affect the Gibbs-manifold tangency test in that case.

A fully specified three-level thermal-reset member gives a second instructive result. Its Gibbs curve is not invariant, and transverse entropy initially grows from zero. Nevertheless, its mean-energy scalar has an **exact closed response law with zero residual**. A restricted small-initial-signal regime also admits a rigorous uniform relative-entropy bound. Thus transient entropy growth disproves universal monotone contraction, not every possible controlled operating regime.

These are mathematical results within declared benchmark assumptions, not physical validation of a matter/state/bath law. No action, Z_eff, V_eff, FR coupling or gravity prediction is claimed.

## 1. Definitions and what remains an input

Keep H, K = β_T H and σ = exp(−K)/Tr exp(−K) fixed. Let k_n = β_T E_n, μ₀ = Tr(σK), A = K − μ₀I and v = Tr(σA²) > 0. The scalar is φ = [Tr(ρK) − μ₀]/√v.

The retained Gibbs state is

$$
\rho_*(\phi)=\frac{e^{-(1-\lambda(\phi))K}}{Z_\lambda},\qquad
\operatorname{Tr}(\rho_*K)=\mu_0+\sqrt v\phi.
$$

Its exact entropy projection identity is

$$
D(\rho\Vert\sigma)=D_{\rm red}(\phi)+\Delta,
\quad D_{\rm red}=D(\rho_*\Vert\sigma),\quad
\Delta=D(\rho\Vert\rho_*).
$$

The user specified the GKSL family but not numerical rates, a tolerance or a many-level source/bath model. The numerical examples below therefore use explicitly declared **synthetic fixtures**, not inferred physical parameters. The source J remains prescribed; no map from a conserved physical matter stress tensor is derived.

## 2. General population and source test

For the proposed jumps L_mn = √Γ_mn |m⟩⟨n| and diagonal H_J, write p_n = ρ_nn. For arbitrary coherences,

$$
\dot p=Qp,\qquad
Q_{mn}=\Gamma_{mn}\ (m\ne n),\quad
Q_{nn}=-\sum_{m\ne n}\Gamma_{mn}.
$$

Diagonal jumps m = n contribute dephasing, not population transfer. Since the Hamiltonian commutator has zero diagonal, **Q contains no J when the rates are fixed**. Hence

$$
\phi[J](t)=\phi[0](t),\qquad
\frac{\delta\phi(t)}{\delta J(s)}=0
$$

for the same initial state and fixed reference. Changing the diagonal coefficients m_n cannot repair this. On the Gibbs curve the Hamiltonian commutator vanishes altogether, so tangency is a population-kinetics question.

Calling the rates thermal also requires a specified balance condition. For a bath at β_T equilibrating the instantaneous H_J, bidirectional rates would obey

$$
\frac{\Gamma_{mn}(J)}{\Gamma_{nm}(J)}
=e^{-\beta_T[(E_m-E_n)+g_JJ(m_m-m_n)]}.
$$

Rates fixed at bare-H balance do not generally satisfy this for a nontrivial drive. On a connected transition graph, maintaining that ratio for all J with fixed rates requires m_m = m_n across every edge, making the Hamiltonian perturbation an identity shift.

This distinguishes the written family from earlier D1: D1's thermal target and jump rates explicitly depended on J.

## 3. General tangency and scalar-closure criteria

Let p_*(φ) denote the diagonal of ρ_*(φ), and define

$$
b=Q^Tk,\qquad
f(\phi)=\frac{b\cdot p_*(\phi)}{\sqrt v}.
$$

The Gibbs curve is invariant only if

$$
\boxed{Qp_*(\phi)=\partial_\phi p_*(\phi)f(\phi)}
$$

throughout the claimed domain. For this diagonal-drive, fixed-rate family, neither side depends on J.

For every state, the scalar response is exactly

$$
\dot\phi=f(\phi)+r_\phi,\qquad
r_\phi=\frac{b\cdot[p-p_*(\phi)]}{\sqrt v}.
$$

Because p and p_* share normalization and mean k, any affine-in-k part of b cancels from this residual. For arbitrary real a₀,a₁,

$$
\boxed{|r_\phi|\le
\frac{\sqrt2}{\sqrt v}\|b-a_0\mathbf1-a_1k\|_\infty\sqrt\Delta.}
$$

This follows from the trace-distance bound supplied by relative entropy, with natural logarithms. It is an observable-specific response bound; it can be sharper than a bound on the full generator.

In particular, exact closure for all states is equivalent to

$$
\boxed{Q^Tk\in\operatorname{span}\{\mathbf1,k\}.}
$$

Necessity follows because all sufficiently small population differences with zero normalization and energy contrast are allowed around an interior state. Thus b must annihilate their common kernel. Sufficiency follows directly from the cancellation above.

For two nondegenerate levels, span{1,k} is the entire population space, so this closure criterion is automatic. For three or more levels it is a genuine restriction. Exact observable closure does **not** imply that the entire state lies close to the Gibbs curve.

## 4. Primary fixture: a thermal-reset GKSL generator

Choose N = 3, β_T = γ = 1 and energies (0,1,2). The fixed reference probabilities are approximately

$$
\pi=(0.665240956,\ 0.244728471,\ 0.090030573),
\quad \mu_0=0.424789617,
\quad v=0.424404545.
$$

Choose

$$
\Gamma_{mn}=\gamma\pi_m\quad\text{for all }m,n.
$$

Including the diagonal jumps is an explicit fixture choice allowed by the written sum. It makes the complete dissipator

$$
\mathcal L_{\rm bath}[\rho]=\gamma[\sigma\operatorname{Tr}\rho-\rho].
$$

The off-diagonal population rates satisfy bare thermal detailed balance, Γ_mn π_n = Γ_nm π_m. The full finite-time state is

$$
\rho(t)=\sigma+z\,U_J(t)[\rho(0)-\sigma]U_J(t)^\dagger,
\qquad z=e^{-\gamma t}.
$$

Here U_J is the unitary generated by the diagonal H_J, including prescribed time-dependent J. Since U_J commutes with σ, this is a convex mixture of a unitary channel and replacement by σ. Complete positivity and trace preservation are immediate. Full-rank inputs remain full rank. The state approaches σ, a point of the retained manifold.

### 4.1. The Gibbs curve is not invariant

Initialize on the Gibbs curve with parameter λ_i ≠ 0. All states remain diagonal, so p(t) = (1−z)π + z p_i. For equally spaced three-level energies, every Gibbs distribution obeys p₀p₂ − p₁² = 0.

Write π = a(1,r,r²), p_i = c(1,u,u²). Direct multiplication gives

$$
p_0(t)p_2(t)-p_1(t)^2
=z(1-z)ac(r-u)^2>0
$$

for 0 < z < 1 and r ≠ u. Thus the trajectory immediately leaves the Gibbs curve even though it starts exactly on it.

At λ_i = 0.4, the norm of the generator tangency residual is approximately 0.0152567. Analytically, Δ(0) = 0 while Δ(t) > 0 at every finite t > 0, before tending to zero as t tends to infinity. This rules out universal monotone transverse-entropy decay and any bound Δ(t) ≤ C exp(−κt)Δ(0).

Convergence to the common equilibrium point σ is not the same as a normally contracting invariant Gibbs manifold.

### 4.2. The scalar response nevertheless closes exactly

Here Q = γ(π1ᵀ − I), giving

$$
Q^Tk=-\gamma(k-\mu_0\mathbf1).
$$

Consequently,

$$
\boxed{\dot\phi=-\gamma\phi,\quad f=-\gamma\phi,\quad r_\phi=0}
$$

for every initial state, including coherent ones. It is independent of J. The ratio |r_φ|/|f| is zero wherever f ≠ 0, and undefined as 0/0 at f = 0; the absolute residual is still exactly zero there.

This shows why the proposed three tests must be interpreted separately. Entropy growth can invalidate a state-reduction claim without invalidating exact closure of one observable. Conversely, an exact closed observable can have no matter-source response.

## 5. A rigorous relative-entropy operating regime

The following restricted result does establish controlled state reduction for this fixture, without claiming monotone Δ.

Assume the initial state is ρ_*(φ_i), with 0 < λ_i < 1. The reset population at time t has φ(t) = zφ_i. On the retained segment, let

$$
\|\partial_\phi^2p_*(\phi)\|_2\le B,\qquad
\lambda_{\min}(\rho),\lambda_{\min}(\rho_*)\ge\mu>0,
\qquad D_{\rm red}''\ge c>0.
$$

The interpolation error of a twice differentiable curve gives

$$
\|p(t)-p_*(z\phi_i)\|_2
\le\frac B2\phi_i^2z(1-z).
$$

For completeness, the corresponding second-derivative remainder has nonnegative kernel (1−z)u on [0,zφ_i] and z(φ_i−u) on [zφ_i,φ_i]. Its total weight is φ_i²z(1−z)/2. The relative-entropy Hessian bound on this full-rank domain gives

$$
\Delta\le\frac1{2\mu}\|p-p_*\|_2^2,
\qquad D_{\rm red}(z\phi_i)\ge\frac c2z^2\phi_i^2.
$$

Therefore, at every finite t ≥ 0,

$$
\boxed{\frac\Delta{D_{\rm red}}
\le\frac{B^2\phi_i^2}{4\mu c}(1-z)^2
\le\frac{B^2\phi_i^2}{4\mu c}.}
$$

### Explicit conservative constants

For this fixture throughout 0 ≤ λ ≤ 1, valid choices are

$$
\mu=\pi_2,\qquad c=v,\qquad B=8/v+1.
$$

Here D_red'' = v/Var_{p_*}(K). Since K lies in [0,2], its variance is at most 1, proving c = v. The thermal variance for b = 1−λ is (2 cosh b + 4)/(1 + 2 cosh b)²; it increases as λ goes from zero to one, so it is at least v. All Gibbs probabilities on the segment, and their reset mixtures with π, are at least π₂.

To bound curvature, write w = Var_{p_*}K, a_n = k_n − mean_{p_*}K and κ₃ = mean_{p_*}(a³). Differentiating with respect to the normalized mean coordinate yields

$$
p_{*,n}''=v p_{*,n}
\left[\frac{a_n^2}{w^2}-\frac1w-\frac{a_n\kappa_3}{w^3}\right].
$$

Using |a_n| ≤ 2, |κ₃| ≤ 2w, w ≥ v and ||p_*||₂ ≤ 1 proves B = 8/v + 1.

For λ_i = 0.001, φ_i ≈ 0.000651730. The analytic bound is

$$
\frac\Delta{D_{\rm red}}\le0.0010951<0.01.
$$

Thus the relative error is certified below an **illustrative 1% tolerance for all finite times**, not merely sampled times. The same bound covers 0 < λ_i ≤ 0.001. This tolerance is a mathematical test threshold, not a user-approved physical accuracy requirement.

### Sampled behavior outside that certified small regime

The grid below covers t in [0,8] with 401 points. These maxima are numerical diagnostics, not continuous-time certificates.

| Initial λ_i | Maximum sampled Δ/D_red | In percent |
|---|---:|---:|
| 0.001 | 8.13 × 10⁻⁸ | 0.00000813% |
| 0.1 | 0.0008394 | 0.08394% |
| 0.4 | 0.0145073 | 1.45073% |
| 0.8 | 0.0614554 | 6.14554% |

The conservative analytic bound need not certify every numerically acceptable case. The larger cases demonstrate that relative control is not universal.

Nor can the criterion hold for every full-rank initial state: a small coherent perturbation of σ with unchanged diagonal has φ = 0 and D_red = 0, but Δ > 0. A domain restriction or absolute-error convention at scalar zeros is unavoidable.

## 6. Secondary fixture: generic thermal kinetics need not close energy

To avoid confusing the reset subcase with the entire family, use symmetric conductances w₀₁ = 0.1 and w₁₂ = 0.03, with Γ_mn = w_mn/π_n for m ≠ n and zero diagonal rates. This is an irreducible three-level thermal population chain satisfying the same bare detailed balance.

For this Q, Qᵀk is not affine in k. Exact scalar closure therefore fails generically. Twenty seeded full-rank synthetic quantum states verify both a nonzero response residual and the stated bound |r_φ| ≤ C√Δ. The constants, Q matrix and residual coefficients are recorded in the results file.

This secondary test still has zero matter susceptibility with respect to the written fixed-rate diagonal J drive.

## 7. Minimal candidate correction for source excitation—not yet adopted

One explicit D1-compatible modification is to let the bath target follow the driven Hamiltonian:

$$
\pi_J=\frac{e^{-\beta_T H_J}}{Z_J},\qquad
\Gamma_{mn}(J)=\gamma\pi_{J,m}.
$$

Then the scalar equation closes exactly relative to the fixed reference:

$$
\dot\phi=-\gamma\phi+
\frac\gamma{\sqrt v}[\operatorname{Tr}(\pi_JK)-\mu_0].
$$

Writing M = Σm_nP_n, its small-source susceptibility in convention exp(−iωt) is

$$
\chi_{\phi J}(\omega)=
-\frac{\gamma\beta_Tg_J\operatorname{Cov}_\sigma(K,M)}
{\sqrt v(\gamma-i\omega)}.
$$

A nonzero covariance supplies a nonzero response. This changes the generator and must be declared; it is not a consequence of adding H_J alone. It also does not establish Gibbs-manifold preservation or relative entropy control under arbitrary driving. Those tests would have to be repeated. The physical matter coupling and bath law remain assumptions until independently derived.

## 8. Classification and scope

**A = verified mathematical result within stated definitions; B = conditional benchmark conclusion; C = unresolved; D = failed assertion as stated.** None of these labels means observational validation.

| Test or assertion | Result |
|---|---|
| Exact Gibbs information-projection identity | A: holds, including coherent states |
| Fixed-rate diagonal J drive excites φ | D: susceptibility is exactly zero |
| Primary three-level Gibbs curve invariant | D: analytic counterexample |
| Primary Δ nonincreasing for every initial state | D: grows from zero for Gibbs initial states away from σ |
| Primary full state approaches σ | A within the reset model |
| Primary scalar response closes exactly | A: r_φ = 0, but no source excitation |
| Small initial Gibbs family has uniform relative control | B: analytic certificate on the declared regime |
| Generic thermal population generator closes φ exactly | D: secondary fixture fails the affine-energy criterion |
| General observable residual bounded by √Δ | A under the stated GKSL/reference assumptions |
| Physical matter–state–bath response law | C: not derived |
| T3 complete for the unified framework | Not established; only the specified cases are classified |

If all required tests succeed, the conclusion is **a model- and regime-specific controlled reduced response**, with a declared tolerance and time/source domain. It is not a universal reduction theorem merely because one generator passes. If the intended role is matter excitation, nonzero source susceptibility must also be checked.

The verifier passes **33 named symbolic/synthetic checks**, some of which verify counterexamples rather than positive claims. Full GKSL evolution is checked against the analytic channel, not only a classical population solver. Source/projection identities, positivity, detailed balance and entropy/residual bounds are included. Source/note/code hashes and package versions are recorded.

Reproduce from the workspace root:

```bash
python3 co-scientist-outputs/many-state-gksl-t3-v1/verify_many_state.py
```

Earlier checkpoints are unchanged. All states and rates are synthetic; no observed gravity data or reserved pulsar measurement bodies were accessed.
