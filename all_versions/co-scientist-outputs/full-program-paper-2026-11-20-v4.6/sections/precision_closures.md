<!-- SECTION:status -->
### 1.2.1. Theorem-status convention and computational evidence

[[CONTRACT:Documentary status convention; mathematical proof, computation, physical applicability and registration remain separate.]]

The following badges supplement the eight evidentiary roles and six frontier-register categories. They are not an ordinal evidence scale and do not overwrite the local seven-field contracts.

| Badge | Meaning and restriction |
|---|---|
| PROVEN | A written formal mathematical argument establishes the stated result on its declared domain. All hypotheses remain part of the theorem; this does not mean assumption-free or physically verified. |
| ESTABLISHED | A specified finite computational claim has been reproduced with declared inputs, software, tolerances and coverage. This is not a general proof or physical confirmation. |
| CONDITIONAL | A mathematical implication is available, but its stated model/application inputs remain supplied or unverified. A result may be PROVEN as mathematics and CONDITIONAL in its physical application. |
| CONJECTURAL | A candidate structure or closure ansatz is proposed without a completed derivation/physical consistency proof. |
| OPEN | The relevant proof, construction or validation obligation remains unsatisfied. |
| FORMALIZABLE / NOT REGISTERED | Administrative status of the empirical plan: definitions can be specified, but this is neither a freeze nor an executed/validated test. |

Upper-case ESTABLISHED is reserved for the scoped computational badge. Ordinary historical prose using “established” retains its context, not a newly assigned computational status. A passing computational counterexample can establish a failure of a broader inference; it does not validate that inference. No badge promotes a mock into a physical observation.

| Item | Current reading |
|---|---|
| T3 core | PROVEN for T3A–T3E in the stated fixed-reference domains; no universal state reconstruction |
| T4C | PROVEN covariance identity; nondegeneracy and the nonzero aligned component remain required where used |
| T4D | PROVEN weak-static limiting threshold, not an arbitrary finite-source/history identity |
| T4F-L1 | PROVEN finite maximum-entropy construction for a specified strictly feasible constraint policy |
| T4F-L4 | PROVEN local sensitivity bound in §12.15; physically useful class robustness remains OPEN |
| T5-OD overdamped reduction | CONDITIONAL singular-perturbation result in §14.3, starting from a supplied dissipative effective equation |
| T6A-L1 finite evolution | CONDITIONAL finite-dimensional ODE theorem from Appendix O.5, not a continuum metric theorem |
| T6A-METRIC informational stress | CONJECTURAL candidate metric closure ansatz in §15.3 |
| T7 gravity matching | OPEN |
| T8 protocol | FORMALIZABLE / NOT REGISTERED; eligibility, predictive bridge, calibration, freeze, testing and replication gates remain OPEN |

<!-- SECTION:l4 -->
### 12.15. T4F-L4 — Local reference sensitivity bound

[[CONTRACT:PROVEN local sensitivity bound under the compact-convex nondegenerate C1 hypotheses; physical reference robustness is not established.]]

**Domain.** Fix a finite-dimensional representation, a linear identity gauge (for example Tr K=0), Hermitian source M and the same real symmetrized covariance convention throughout. Recompute the normalized Gibbs state consistently as σ(K)=e^(−K)/Tr(e^(−K)). Let C be a nonempty compact convex set in the gauge-fixed real operator space, contained in an open neighborhood where the score is C1. Assume throughout C that v(K)=Var_σ(K)>0 and w(K)=Var_σ(M)>0, with uniform positive lower bounds. Let the declared admissible class be a nonempty subset of C. For c(K)=Cov_σ(K,M), define

$$
r^2(K)=\frac{c(K)^2}{v(K)w(K)},\qquad
R_K=\sup_{K_1,K_2\in\mathcal K_{\mathrm{adm}}}
|r^2(K_2)-r^2(K_1)|,\qquad
L_K=\sup_{K\in C}\|Dr^2(K)\|.
$$

The derivative norm is the dual of the declared operator norm. Continuity of the derivative and compactness make L_K finite. A pair of nearby references outside this common regular domain is not covered merely because their separation is small.

**Theorem and proof.** The segment K_1+s(K_2−K_1) stays in C by convexity. Apply the fundamental theorem of calculus along it:

$$
r^2(K_2)-r^2(K_1)=
\int_0^1Dr^2(K_1+s(K_2-K_1))[K_2-K_1]ds.
$$

Taking absolute values and then the supremum gives the exact finite bound

$$
R_K\le L_K\operatorname{diam}(\mathcal K_{\mathrm{adm}})
\le L_K\delta_K
\quad\text{if}\quad
\operatorname{diam}(\mathcal K_{\mathrm{adm}})\le\delta_K.
$$

No quadratic Taylor remainder is needed. C1 regularity alone gives a first-order little-o remainder, not automatically a quadratic big-O remainder. In the finite fixed-source Gibbs setting the score is in fact smooth away from its variance degeneracies, but a proof invoking only C1 should not silently assume bounded second derivatives.

**A usable moment bound.** If v≥v_0>0, w≥w_0>0 and the derivative norms of c,v,w are bounded by c_1,v_1,w_1 on C, quotient differentiation and c²≤vw give

$$
L_K\le\frac{2c_1}{\sqrt{v_0w_0}}+
\frac{v_1}{v_0}+\frac{w_1}{w_0}.
$$

The constants must be established for the declared domain. Differentiating c,v,w includes the Gibbs-state derivative, not just the explicit K factors. With varying source or internal-space representation, their changes require additional terms and identifications; this fixed-M theorem does not cover them silently.

**What is proved:** local class sensitivity control. **What is not proved:** a physically justified reference class, a small useful constant, R_K<ε for a chosen scientific tolerance, or reference universality. A large finite bound can be uninformative. The tolerance remains REQUIRED — UNSET for physical candidates. Failure of a particular sufficient bound to certify ε is not proof that the actual R_K exceeds ε.

The direct-map or equilibrium estimates of Appendix O.3 may bound the diameter only for the inputs and hypotheses they actually control. They do not place arbitrary independently selected reference policies in the same neighborhood. T4F-L5 universality remains an open program requiring a specified limit and appropriate uniform control; neither L1 nor this local lemma proves it. A score change is not automatically a measured physical change without the separate observable bridge.

<!-- SECTION:action -->
### 13.2. Supplied dissipation is not action emergence

[[CONTRACT:CONDITIONAL effective-equation starting point; microscopic action emergence and bath elimination remain OPEN.]]

The candidate ordinary action

$$
S_0[\phi]=\int_0^T\left[\frac m2\dot\phi^2-
\frac k2\phi^2+J(t)\phi\right]dt
$$

gives mφ̈+kφ=J by Euler–Lagrange variation, with the declared endpoint conditions. It does not give γφ̇. The comparison theorem in §14.3 explicitly assumes that a dissipative effective equation is already available. This can be supplied as a model input; claiming a microscopic derivation requires the bath, coupling, initial preparation, fluctuation/noise and initial-slip terms and the actual elimination argument.

Thus the adopted result is called **Conditional Overdamped Reduction Theorem**, not “action emergence completed.” The exact finite Gaussian influence-action component in §13.1 remains valid under its own supplied model; this new theorem neither erases that component nor upgrades it to a derivation for the informational coordinate. A conserved or bounded-below energy is not the same as a bounded action on an unrestricted history class. Any action-stability/coercivity statement must specify its admissible variations, norm, boundary conditions and parameter domain.

<!-- SECTION:overdamped -->
### 14.3. T5-OD — Conditional overdamped reduction theorem

[[CONTRACT:CONDITIONAL singular-perturbation theorem from a supplied damped equation; no completed microscopic bath elimination or informational action emergence.]]

**Assumed dissipative effective equation.** Let m,γ,k>0 be constants and J∈C1([0,T]). Set τ=m/γ, a=k/γ and b=J/γ. Compare

$$
\tau\ddot\phi+\dot\phi+a\phi=b(t),\qquad
\dot\psi+a\psi=b(t),\qquad
\phi(0)=\psi(0),\quad\dot\phi(0)=v_{\mathrm{in}}.
$$

Assume 0<4aτ<1, define d=√(1−4aτ), w=v_in−ψ̇(0), and M_T=sup_[0,T]|ψ̈|. These constants are finite for the stated data. Uniform family/limit claims additionally require a lower bound d≥d_0>0 and uniform bounds on the rescaled initial/source data. Small τ/τ_obs alone does not establish those conditions.

**Position and derivative bounds.** On [0,T],

$$
\|\phi-\psi\|_{\infty,[0,T]}
\le\tau\left(\frac{|w|}{d}+\frac{M_T}{a}\right),
$$

and, pointwise,

$$
|\dot\phi(t)-\dot\psi(t)|
\le\frac{|w|}{d}e^{-t/(2\tau)}
+\frac{2\tau}{d}(a|w|+M_T).
$$

**Proof.** The difference e=φ−ψ solves τë+ė+ae=−τψ̈, e(0)=0, ė(0)=w. Its causal impulse response and two roots are

$$
g(t)=\frac{e^{\lambda_st}-e^{\lambda_ft}}{d},\qquad
\lambda_s=-\frac{2a}{1+d},\qquad
\lambda_f=-\frac{1+d}{2\tau},\qquad
e(t)=\tau w g(t)-\tau\int_0^tg(t-s)\ddot\psi(s)ds.
$$

Here g≥0, sup g≤1/d and ∫₀^∞g=1/a. These give the position bound. The positive impulse response is unimodal and tends to zero, so ∫₀^∞|g′|=2 sup g≤2/d. Also τ|λ_s|≤2aτ and τ|λ_f|≤1, with exp(λ_ft)≤exp(−t/(2τ)). Differentiate the representation for e; g(0)=0 removes the endpoint term, giving the derivative estimate. This proves a finite comparison bound, not only a formal asymptotic expansion.

**Meaning of the first-order law.** In declared dimensionless variables scaled by τ_obs and a nonzero amplitude scale, suppose aτ_obs, |w|τ_obs/amplitude and M_T τ_obs²/amplitude remain bounded, and d≥d_0>0. With ε=τ/τ_obs the position error is O(ε). The derivative has a separate initial layer. After t≥2τ log(1/ε), or uniformly from t=0 for appropriately well-prepared w=O(ε) in those scaled units, the estimates imply

$$
\dot\phi=-\Gamma\phi+\frac{J}{\gamma}+O(\epsilon),
\qquad \Gamma=\frac{k}{\gamma}.
$$

This big-O statement uses the scaled units, uniform constants and stated layer/initial-data restriction. It is not a uniform derivative approximation for arbitrary initial velocities. For a=1,b=0,φ(0)=0 and v_in=1/τ, the exact solution is g(t) and tends to e^(−t) at each fixed t>0 while ψ≡0: a timescale ratio alone permits an order-one position error. With bounded w≠0 the derivative discrepancy already equals w at t=0, independently of τ.

This theorem controls the chosen deterministic trajectory. It does not identify φ with the microscopic informational coordinate, derive damping, replace bath noise, prove reduced-state convergence, or certify a physical local action. The general T5A/T5B programs remain OPEN.

<!-- SECTION:metric -->
### 15.3. T6A-METRIC — Candidate metric closure ansatz

[[CONTRACT:CONJECTURAL metric closure; the tensor divergence is a PROVEN component identity, but conservation and physical joint closure require additional dynamics.]]

**Identifier and status.** This is the proposed candidate metric closure, kept distinct from T6A-L1, the existing conditional finite-ODE theorem in Appendix O.5. It is **CONJECTURAL**, not a metric-evolution theorem. The informational stress is proposed only as a closure ansatz. Covariance follows from the scalar/tensor construction; conservation requires additional dynamical conditions not currently derived.

Assume a smooth Lorentzian metric of signature (−,+,+,+), its Levi–Civita derivative, a real C2 scalar F(x), a real constant A and a differentiable potential V. The candidate is

$$
\mathcal E_{\mu\nu}=G_{\mu\nu}-8\pi G
\bigl(T_{\mu\nu}+I_{\mu\nu}\bigr)=0,
\qquad
I_{\mu\nu}=A\left(\nabla_\mu F\nabla_\nu F-
\frac12g_{\mu\nu}(\nabla F)^2\right)-g_{\mu\nu}V(F).
$$

A supplies the required physical normalization; relative entropy itself is dimensionless and is not a physical free energy without an energy scale. In natural units a dimensionless F needs A of mass dimension two and V of mass dimension four to represent a stress density in four spacetime dimensions. Positive A is the usual independent-scalar kinetic sign in this signature, not a proof of stability of the composite coupled theory. Allowing A to vary introduces additional derivative terms and is outside the constant-A identity below.

**Conservation identity and proof.** Metric compatibility and symmetry of the Hessian of a scalar cancel the gradient-squared derivative terms, yielding

$$
\nabla^\mu I_{\mu\nu}
=\bigl(A\Box F-V'(F)\bigr)\nabla_\nu F.
$$

Thus conservation is **not automatic**. Either F obeys compatible equations, for example A□F−V′=0 when treating it as an independent scalar, or a consistent matter/informational exchange must be supplied:

$$
\nabla^\mu T_{\mu\nu}=Q_\nu,\qquad
\nabla^\mu I_{\mu\nu}=-Q_\nu,\qquad
\nabla^\mu(T_{\mu\nu}+I_{\mu\nu})=0.
$$

If matter is separately conserved, the informational divergence must vanish on the coupled solution. The Einstein Bianchi identity enforces this compatibility; it does not manufacture a missing state/reference equation. A generic prescribed F does not satisfy it. The earlier expression with A only on the outer-product term is not the canonical scalar stress for general A. In a formal dimensionless comparison it has an additional (A−1)∇_ν[(∇F)²]/2 divergence term when the remaining coefficient is normalized to one; dimensional coefficients must also have consistent units.

**Composite informational fields.** One may propose F=D(ρ(x)‖σ(K(x))) or F=D_red(x), or a separately specified invariant combination. This requires a local state/reference assignment, regularity, fiber/transport and coarse-graining conventions. For a genuinely scalar assignment, D is invariant under consistent simultaneous unitary changes of internal representation. Scalar notation alone does not supply covariance of the physical assignment.

Since F is composite, the standard independent-scalar action variation does not automatically give its full physical stress. Variations of ρ,K,σ, internal traces, constraints and metric-dependent maps must be accounted for as required by §15.1. Imposing an independent scalar wave equation on an already specified GKSL/reference evolution may overconstrain the system; compatibility must be proved, not assumed.

The exact entropy split D=D_red+Δ holds on its projection domain. It does not bound gradient-stress error: a small Δ does not imply a small ∇Δ. Using only D_red is a different ansatz, requiring derivative-level reduction control. Near a fixed regular reference, D_red=φ²/2+O(φ³), so a kinetic term built from ∇D_red is not simply the canonical kinetic term for the signed φ; its leading coefficient is proportional to φ². These candidates are not interchangeable by naming them “stronger.”

**GR limit.** For the displayed candidate alone, F≡0 with ∇F=0 and V(0)=0 removes I. A limiting recovery theorem needs controlled ∇F→0 and V(F)→0, as well as disappearance or accounting of other reference/bath/constraint stresses. Merely taking F→0 is insufficient: F_ε(t)=ε[2+sin(t/ε)] is positive and tends uniformly to zero while its gradient does not tend to zero. The inserted Einstein tensor and Newton constant remain inputs, not a derivation of gravity matching.

**Dependencies and completion gate.** The policy-conditioned T4F lemmas, physical T6C reference dynamics, the action/total-variation construction and T7A matching constrain the intended interpretation. They do not yet supply this complete system. A successful candidate must derive or openly posit its fields and couplings, close their dynamics, preserve constraints/admissibility, account for total stress and prove an appropriate metric initial-boundary formulation. A permitted stationary solution can have constant K; “do not freeze an actual dependency by hand” does not forbid derived stationary-reference limits. The joint T6 and T7 programs remain OPEN.

<!-- SECTION:null -->
### 23.1. Population variance null and random sampling statistic

[[CONTRACT:PROVEN Gaussian sampling identities under their stated assumptions; actual pipeline calibration and empirical execution remain OPEN and NOT REGISTERED.]]

**No endpoint change.** The active observable remains the future-block variance in seconds squared, with divisor n, in §22.4; its quadratic primary score and gated rank/replication decision rule remain unchanged. To avoid confusing it with a new endpoint, write Q_V=V_held/V_train here for the already permitted dimensionless descriptive normalization. This clarification changes no frozen choices because no approved freeze or registration exists.

The population null is

$$
H_0:\theta=\frac{\sigma_{\mathrm{held}}^2}{\sigma_{\mathrm{train}}^2}=1,
\qquad Q_V=\frac{V_{\mathrm{held}}}{V_{\mathrm{train}}}.
$$

Q_V remains a random statistic; an equal-population-variance hypothesis does not imply Q_V=1 or E[Q_V]=1. A point forecast of one can be declared as a benchmark if justified, but it is not automatically the exact finite-sample mean.

**Conditional Gaussian theorem.** For two independent iid Gaussian blocks with common positive unknown variance, n,m≥2, using unbiased within-block sample variances s_train² and s_held², the centered sums of squares divided by the common variance are independent chi-square variables with n−1 and m−1 degrees of freedom. Their normalized ratio therefore satisfies

$$
\frac{s_{\mathrm{held}}^2}{s_{\mathrm{train}}^2}
\sim F_{m-1,n-1},\qquad
\mathbb E\left[\frac{s_{\mathrm{held}}^2}{s_{\mathrm{train}}^2}\right]
=\frac{n-1}{n-3}\quad(n>3).
$$

This follows from Gaussian orthogonal decomposition into a sample mean and n−1 independent centered directions, then the definition of the F distribution. The mean uses E[1/χ²_ν]=1/(ν−2) for ν>2. For n≤3 the indicated positive-ratio mean is not finite. Equal population variances do not remove denominator uncertainty.

**The actual divisor must match.** If V_train and V_held both use the divisor equal to their block length, as in the active observable and Appendix N's mock, the corresponding law and expectation are instead

$$
Q_V\sim\frac{n(m-1)}{m(n-1)}F_{m-1,n-1},\qquad
\mathbb E[Q_V]=\frac{n(m-1)}{m(n-3)}\quad(n>3).
$$

For n=80,m=40 this mean is 78/77≈1.012987, consistent with Appendix N; the unbiased-ratio mean would be 79/77. Choosing a variance estimator is not an interchangeable post-outcome correction. For unequal population variances these laws acquire the scale θ.

These are marginal laws over both independent blocks. Conditioning on an already observed training block changes the forecasting-calibration problem. Fitted timing/noise parameters, autocorrelation, common noise, uneven cadence, heteroscedastic errors, adaptive preprocessing or cross-block dependence generally invalidate a direct iid F substitution. Gaussian residuals alone are not sufficient: correlated centered Gaussian quadratic forms need not be scaled chi-square variables. The uncertainty/calibration method must be justified for the actual frozen pipeline, analytically or with permitted development-only simulation/resampling that preserves the relevant structure.

**Current scope.** The new simulation checks exercise only the declared Gaussian benchmark and dependence counterexamples. They do not select or calibrate a real pulsar null. The physical proxy bridge, source/reference/generator rules, eligibility, covariance, thresholds, power and external registration remain REQUIRED — UNSET. No held-out outcomes are opened. The active template and Chapter 22 remain unchanged; this section explains the sampling distinction rather than adding a competing confirmatory statistic.

A named quadratic score is not automatically chi-square distributed, and finite-variance or Gaussian claims require their own assumptions. Negative evidence rejects the declared predictive candidate/family conditional on its auxiliary links. A claim covering “all admissible constructions” needs a fixed class and justified finite or uniform coverage; repeatedly enlarging that class after failure is not a framework-level falsification test. Software reproduction failures and independent empirical disagreements must be diagnosed and reported, not treated as interchangeable proofs about physical truth.
