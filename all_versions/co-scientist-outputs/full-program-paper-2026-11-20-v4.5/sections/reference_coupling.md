## Appendix O. Reference-selection lemmas and conditional finite-state coupling

[[CONTRACT:Scoped mathematical proofs and counterexamples; physical T4F and T6 remain open.]]

This appendix develops the proposed T4F-L1–L3 and T6A-L1 statements within their valid domains. A selected maximum-entropy rule is not a physical selection principle derived from matter. A contraction result needs the correct argument, domain and invariant set. A finite-dimensional local ODE result is not a spacetime field-equation existence theorem. The finite numerical fixtures below supplement, rather than replace, the proofs. The arguments apply standard finite-dimensional entropy, contraction, implicit-function and ODE methods; the framework labels do not claim invention of those methods.

### O.1. T4F-L1 — Maximum-entropy reference existence for a specified constraint policy

[[CONTRACT:Proven finite-dimensional theorem under strict feasibility and a fixed constraint policy; physical reference selection remains an input.]]

**Corrected statement.** Fix a finite-dimensional Hilbert space, a specified collection of Hermitian observables O_i and specified real constraint values c_i for each admissible matter–state pair. Their dependence on matter, state, coarse-graining, preparation and resolution must be part of a fixed policy P, not merely asserted to exist. Assume there is a strictly positive feasible density operator τ. Define

$$
\overline\Omega=\{\omega\ge0:\operatorname{Tr}\omega=1,\quad
\operatorname{Tr}(\omega O_i)=c_i\},\qquad
\Omega=\overline\Omega\cap\{\omega>0\}.
$$

Then von Neumann entropy has a unique maximizer σ_* on the closed set, that maximizer is full rank, and hence it also uniquely maximizes entropy on Ω. There are finite real multipliers with

$$
-\log\sigma_*=aI+\sum_i\lambda_iO_i.
$$

Thus K_can=−logσ_* is a unique canonical modular representative and Tr(exp(−K_can))=1. Alternatively one can choose K=Σλ_iO_i with its partition function, or a traceless representative. Multiplier vectors need not be unique when constraints are redundant; any operator representative without a fixed identity convention is not unique.

**Proof.** The density-operator set is compact. The affine constraints are closed and convex, so the nonempty set Ω-bar is compact and convex. Entropy, with 0 log 0=0, is continuous there and strictly concave on distinct density operators; it therefore has a unique maximizer.

To show it is full rank, suppose a maximizing state ω_0 is singular and consider ω_t=(1−t)ω_0+tτ, with τ>0 feasible. In the kernel of ω_0, the newly positive eigenvalues have positive first-order coefficients, giving an entropy increment A t log(1/t)+O(t), A>0. The nonzero eigenvalue sector contributes only O(t). Thus S(ω_t)>S(ω_0) for sufficiently small t>0, a contradiction. This finite-dimensional eigenvalue perturbation argument applies even when τ and ω_0 do not commute.

At the full-rank maximizer every Hermitian tangent X with Tr X=Tr(XO_i)=0 admits both small signs as feasible perturbations. Entropy stationarity gives Tr[X(logσ_*+I)]=0. The orthogonal complement of that tangent space is span_R{I,O_i}; this gives the multiplier form, without requiring linearly independent constraints. Strict concavity gives uniqueness of σ_*.

**Correction to the proposed proof.** Ω itself is generally not closed: strict positivity is an open condition. Compactness applies to Ω-bar; the full-rank conclusion requires the additional argument above. With only semidefinite feasibility, boundary-only constraints can force a singular maximum and no finite Hermitian logarithm exists.

**What is established.** A single-valued policy-dependent construction F_P(T,ρ)=−logσ_*(T,ρ) exists on its strictly feasible domain. It removes freedom in the maximizing state *after* the observable/constraint policy has been fixed. It does not remove freedom in choosing P, derive its physical adequacy, imply continuity under arbitrary changes in its inputs, or prove H-K. The corollary is restricted to pairs satisfying the full specified policy and strict feasibility, not every matter description for which some unspecified coarse-graining exists.

Strict feasibility also does not ensure a nondegenerate reduction geometry: trace-only constraints give σ_*=I/d, scalar K and Var_σ(K)=0. At the opposite extreme, informationally complete constraints c_i=Tr(ρO_i) force σ_*=ρ and erase D(ρ‖σ_*). The stated assumptions allow both policies. A physically useful, independently specified reference requires more than the existence theorem.

For a qubit with O=Z and c∈(−1,1), σ_*=(I+cZ)/2 and the traceless representative is K=−atanh(c)Z. Its derivative diverges as |c|→1. Existence at each interior point therefore supplies no uniform stability at the feasibility boundary.

### O.2. T4F-L2 — Correct fixed-point hypotheses and the coupled alternative

[[CONTRACT:Conditional contraction theorems for specified invariant complete domains; no physical contraction constant is derived.]]

All operator norms, state norms, identity gauges and comparison spaces must be fixed consistently. For a frozen input state ρ_0 define

$$
G_{\rho_0}(K)=F_P(T,U(\rho_0,K,T)).
$$

Let D_K be a nonempty complete set of gauge-fixed Hermitian operators, G(D_K)⊆D_K, and suppose U is Lipschitz in its **K argument**, with constant b, while F_P is Lipschitz from state norm to operator norm with constant c. If q=cb<1, then G has a unique fixed point in D_K and its iterates converge geometrically.

**Proof.** The two Lipschitz bounds give ||G(K_1)−G(K_2)||≤cb||K_1−K_2||. Completeness and invariance permit the contraction principle. For K_{n+1}=G(K_n), the error is at most q^n||K_0−K_*||. If only the first increment is known, it is at most q^n||K_1−K_0||/(1−q). This is uniqueness in the specified domain and gauge, not over all conceivable reference policies.

A Lipschitz bound on U in ρ at fixed K does not control this map. **Counterexample to the proposed L2 assumptions:** let K=kZ, k∈[−1,1], and

$$
F_P(\rho)=\operatorname{Tr}(\rho Z)Z,\qquad
U(\rho,kZ)=\frac{I+\tanh(2k)Z}{2}.
$$

F_P can itself be realized by L1 using the chosen constraint c(ρ)=−tanh(TrρZ). It is 1-Lipschitz from trace norm to operator norm. U is independent of ρ, so its proposed L_U in that argument is zero. Nevertheless G(k)=tanh(2k) has three fixed points, approximately 0 and ±0.957504024. All reset output states are full rank. The incorrect product L_F L_U=0 therefore does not establish uniqueness.

**A one-step fixed point is not necessarily a joint equilibrium.** K_*=F_P(T,U(ρ_0,K_*,T)) does not imply U(ρ_*,K_*,T)=ρ_* when ρ_*=U(ρ_0,K_*,T). An explicit one-step-versus-joint counterexample is included in the verifier.

**Correct coupled theorem.** Let D_ρ be a nonempty complete invariant state set, for example density matrices satisfying ρ≥mI for a fixed m>0, and define H(ρ)=U(ρ,F_P(T,ρ),T). Assume

$$
\|U(\rho_1,K_1,T)-U(\rho_2,K_2,T)\|
\le a\|\rho_1-\rho_2\|+b\|K_1-K_2\|,
\qquad
\|F_P(T,\rho_1)-F_P(T,\rho_2)\|\le c\|\rho_1-\rho_2\|.
$$

If a+bc<1 and H(D_ρ)⊆D_ρ, then H has a unique fixed point ρ_* and K_*=F_P(T,ρ_*) satisfies both joint fixed-point equations. The proof is the same contraction argument with constant a+bc. The open full-rank set alone is not a complete Banach domain. A contraction test failing its sufficient inequality is inconclusive, not proof of multiple equilibria or physical instability. Neither theorem supplies an actual microscopic U or a measured contraction constant.

### O.3. T4F-L3 — Parameter stability and restricted alignment consequences

[[CONTRACT:Conditional local/uniform sensitivity theorems; nondegeneracy and a consistent Gibbs pair are required for alignment and entropy-ratio claims.]]

For a directly evaluated K=F_P(T,ρ) with ρ supplied independently, an assumed Lipschitz bound on F_P already proves continuity of that direct map; no fixed-point theorem is needed. That is different from perturbing a self-consistent equilibrium. For the latter, use a parameter-dependent fixed-point map G_θ on a common invariant complete domain, where θ includes the specified matter, preparation, geometry and other physical inputs. Suppose every G_θ is uniformly q-contractive, q<1, and

$$
\|G_{\theta'}(K)-G_\theta(K)\|
\le L_T\|T'-T\|+L_p\|p'-p\|.
$$

Then the corresponding fixed points satisfy the **finite perturbation bound**

$$
\|K_*(\theta')-K_*(\theta)\|
\le\frac{L_T\|T'-T\|+L_p\|p'-p\|}{1-q}.
$$

**Proof.** Subtract the two fixed-point equations, add and subtract G_θ'(K_*(θ)), apply the contraction and parameter bound, and move q times the unknown difference to the left. Bounds on F alone do not bound the parameter response of U; the composite G and its actual dependencies must be controlled.

If G is jointly C1 near a base fixed point and ||D_KG||<1 there, the implicit-function argument gives a locally unique C1 branch and

$$
D_\theta K_*=(I-D_KG)^{-1}D_\theta G.
$$

The linearized perturbation formula has a higher-order remainder; it is not an exact equation for arbitrary finite δK. Continuity of derivatives and a sufficiently small common neighborhood are needed to obtain a uniform finite bound from a pointwise Jacobian condition. Local parameter branches are not uniqueness on the entire admissible configuration space.

**Norm-test correction.** ||D_KG||≥1 only defeats that particular norm-contraction test. It does not imply absence of a stable fixed point. The linear map A=((1/2,2),(0,1/2)) has Euclidean operator norm greater than one, but A^n→0 and its unique fixed point is asymptotically stable. Transient growth still needs control; a change to a useful norm is an additional declared choice.

**Alignment corollary, corrected.** Recompute σ(K)=e^(−K)/Z consistently. On a bounded finite-dimensional reference neighborhood with fixed or appropriately Lipschitz source M, require uniform positive lower bounds on Var_σ(K) and Var_σ(M). The Gibbs map is smooth there and the covariance moments are Lipschitz. The moment bound in §12.6 therefore supplies a finite C_r such that

$$
|r^2(K',M)-r^2(K,M)|\le C_r\|K'-K\|.
$$

This is not true as a defined normalized score for “any M”: M=I has zero variance. Nor is there a uniform constant near Var(K)=0. With M=Z, K_1=εZ and K_2=εX, the consistent Gibbs references give r_1²=1 and r_2²=0 while ||K_1−K_2||=√2 ε→0. The lost variance floor, not a discontinuity of a nondegenerate local theorem, explains this failure.

**Reduction corollary, corrected.** If s=r² and both scores obey s≥s_min>0, then η=(1−s)/s satisfies

$$
|\eta'-\eta|=\frac{|s'-s|}{ss'}\le\frac{|s'-s|}{s_{\min}^2}.
$$

Identifying η with an entropy ratio remains the commuting **weak-static limit** of Chapter 9, not a finite-source identity Δ_ss/D_red=η. A uniform neighborhood statement about finite-source reduction additionally needs uniform remainder, reference/state-domain and nonzero-denominator control. At scalar zeros use the mixed absolute/relative convention; do not divide by D_red=0.

The proposed acceptance R_K<ε_K remains a robustness program over a specified nondegenerate class. Neither continuity nor a sampled neighborhood proves that its chosen physical tolerance is met. A large derivative or failed sufficient test is not an automatically falsified physical mechanism; the actual registered candidate/domain claim must be tested.

### O.4. Gibbs differentiation and exact-reference compatibility

[[CONTRACT:Exact finite-dimensional component identities; the proposed relaxation law does not automatically preserve the algebraic reference-selection constraint.]]

For a differentiable finite Hermitian K(t), Gibbs differentiation gives the **exact tangent identity**

$$
\dot\sigma=-\int_0^1\sigma^s
\left(\dot K-\operatorname{Tr}(\sigma\dot K)I\right)
\sigma^{1-s}\,ds.
$$

It is not restricted to commuting perturbations, and it has zero trace. It follows by differentiating the matrix exponential under its integral formula and differentiating Z. Calling the derivative a tangent/first-order map does not make the displayed time-derivative identity an approximate replacement.

If the desired constraint is K=F_P(T,ρ,g), differentiating it requires

$$
\dot K=D_TF_P[\dot T]+D_\rho F_P[\dot\rho]
+D_gF_P[\dot g]+\partial_tF_P,
$$

with the declared internal-space transport added where appropriate. In contrast, for the proposed relaxation law and error E=K−F_P along the trajectory,

$$
\dot K=-\alpha_KE,\qquad
\dot E=-\alpha_KE-\frac{d}{dt}F_P(T,\rho,g).
$$

Even when E(0)=0, a changing target generally gives nonzero error immediately. The relaxation ansatz is a different reference-dynamics model, not exact preservation of the instantaneous maximum-entropy constraint. A scalar target F(t)=t gives E(t)=−(1−e^(−α_Kt))/α_K from E(0)=0. Adding the target derivative can formally enforce a servo constraint, but when that derivative contains the evolving variables it creates an implicit system whose solvability must be established. Eliminating K algebraically is an alternative.

For a constant external target F_0, K(t)=F_0+e^(−α_Kt)(K(0)−F_0). This is reference-frozen only if initialized at the target (or explicitly constrained constant), not merely because F_0 is an external constant. Fixed metric evolution likewise gives a fixed-background benchmark, not completion of physical source/reference construction.

### O.5. T6A-L1 — Conditional local existence for a specified finite-dimensional ansatz

[[CONTRACT:Conditional finite-dimensional ODE theorem and trajectory-positivity proof; no continuum metric PDE, physical action or full constraint-propagation theorem is established.]]

**Corrected setting.** Work in a finite-dimensional real coordinate space of Hermitian trace-one ρ, traceless Hermitian K, geometric variables q and, when required for closure, matter variables m. For the relaxation ansatz use the linear traceless gauge and convert F_P to that same representative. Relaxing between canonical operators −logσ does not generally preserve their nonlinear normalization Tr(e^(−K))=1, although the normalized Gibbs map itself remains defined. A geometric coordinate chart must encode a nondegenerate Lorentzian metric and any independent momenta/auxiliary/gauge variables needed by the chosen evolution. If T is externally prescribed, the result is only conditionally driven; autonomous closure requires T=T(ρ,K,q,m) and a specified matter evolution.

Choose the actual coefficient maps, not just their names. On an open neighborhood in this finite coordinate space assume joint local Lipschitz regularity of H=H†, F_P, the geometric and matter vector fields, nonnegative γ and α_K, with locally bounded coefficients. Consider

$$
\dot\rho=-i[H,\rho]+\gamma(\sigma(K)-\rho),\qquad
\dot K=-\alpha_K(K-F_P),\qquad
\dot q=f_q,\qquad\dot m=f_m.
$$

The formula for a linear extension of the reset part is γ(σ Trρ−ρ); on the trace-one trajectory it is the displayed reset equation. Let initial ρ be positive semidefinite with unit trace, K finite, and q in the declared nondegenerate chart. Then the specified finite system has a unique local solution, preserves trace/Hermiticity/state positivity, and has a differentiable compatible Gibbs state σ(K). Strictly positive ρ(0) remains strictly positive while the solution and integrated rates remain finite. Geometric chart membership persists for a sufficiently short interval by continuity. No Einstein constraint, energy law or exact K=F_P constraint is inferred.

**Proof of existence.** The Gibbs map is smooth for finite Hermitian K. The selected vector field extends locally to the ambient Hermitian/real coordinate neighborhood and is locally Lipschitz; the local ODE theorem applies. Trace remains one because its scalar derivative is γ(1−Trρ). Hermiticity follows from the chosen coefficients.

**Proof of positivity.** Along the resulting trajectory define Γ(t)=∫₀ᵗγ(s)ds and the unitary propagator V generated by its actual Hermitian H(t). Variation of constants gives

$$
\rho(t)=e^{-\Gamma(t)}V(t,0)\rho(0)V(t,0)^\dagger
+\int_0^t e^{-[\Gamma(t)-\Gamma(s)]}\gamma(s)
V(t,s)\sigma(s)V(t,s)^\dagger ds.
$$

All weights and operators in this expression are positive, and their traces sum to one. For full-rank initial data,

$$
\lambda_{\min}(\rho(t))\ge e^{-\Gamma(t)}\lambda_{\min}(\rho(0))>0.
$$

This proves the trajectory statement for the supplied reset ansatz. With state-dependent H/K/rates the overall initial-state-to-solution map need not be affine and is not generally a CPTP quantum channel. Pointwise “GKSL-type” notation alone does not establish complete positivity of a nonlinear feedback map. A physically claimed reduced channel needs a specified linear preparation/environment construction or the appropriate conditional/instrument description.

**Exact-reference alternative.** If F_P is sufficiently regular, one can instead substitute K=F_P(T,ρ,q) and σ=σ(F_P) into a specified locally Lipschitz state/geometric/matter vector field. The same finite ODE argument then applies if this substitution is well-defined, with its actual dependencies and domains. K follows by the chain rule in O.4, not independently by the relaxation equation. This remains a conditional construction with supplied physical laws.

**Why the field theorem remains open.** A C² spacetime metric is a regularity description, not a proof that a spatial-derivative evolution is a locally Lipschitz self-map in a specified complete function space. A continuum claim must supply its gauge, appropriate metric phase variables, boundary/constraint equations and hyperbolic/other well-posedness estimates, including derivative loss. The finite ODE result does not supply them. Arbitrarily postulating a metric vector field is not deriving T6A or T7.

### O.6. T6A-L2–L7 obligation ledger and instantaneous entropy geometry

[[CONTRACT:Open joint-physical obligations with explicitly separated proved kinematic/finite-model components.]]

| Identifier | Established component | Still required for the joint physical claim |
|---|---|---|
| T6A-L1 | Local existence for the specified finite ODE and its alternative algebraic-reference branch | Derived physical state/reference/matter/metric equations and a continuum initial-boundary formulation |
| T6A-L2 | Reset-ansatz trajectory positivity and a full-rank lower bound | Correct reduced-channel/conditional interpretation and admissibility for the actual coupled theory |
| T6A-L3 | Exact Gibbs differentiation; chain rule for a selected differentiable reference law | Compatibility of the chosen reference evolution; naive target relaxation fails exact K=F_P |
| T6A-L4 | All actual metric dependencies must be varied | A defined geometry/internal-space identification and controlled alignment domain under metric changes |
| T6A-L5 | Instantaneous Gibbs entropy projection remains an identity on its domain | Dynamical observable closure, moving-reference corrections and uniform reduction-error control |
| T6A-L6 | Unit trace for the specified reset law | Energy/charge statements from the full symmetries and bath/matter/metric accounting |
| T6A-L7 | A specified homogeneous constraint-error system propagates zero initial constraints | Derivation and well-posedness/stability of that system for all physical/geometric constraints |

**Instantaneous identity, not automatic dynamical closure.** At each time with full-rank σ(t), nonconstant K(t), an interior retained mean and the matching information projection ρ_*(t), the proof of §6.2 applies pointwise:

$$
D(\rho(t)\Vert\sigma(t))=
D(\rho_*(t)\Vert\sigma(t))+D(\rho(t)\Vert\rho_*(t)).
$$

ρ_* must be recomputed with the current reference and constraint. This is not a statement that a previous fixed family remains invariant. The moving scalar instead obeys

$$
\dot\phi=\frac{\operatorname{Tr}(\dot\rho K)+\operatorname{Tr}(\rho\dot K)-\dot\mu_0}{\sqrt v}
-\frac{\phi\dot v}{2v},\qquad
\mu_0=\operatorname{Tr}(\sigma K).
$$

Thus the fixed-reference adjoint-span criterion by itself does not close the coupled moving-reference dynamics. Reference/variance degeneracies and scalar-zero relative-error failures remain possible. The identity fails as an asserted formula if its projection/domain hypotheses are dropped; it is not dynamical evidence for those hypotheses.

For constraints C=0, a derived well-posed system dC/dt=A(t)C would preserve exact zero initial constraints. Its stability to small/numerical violations additionally needs propagator bounds. Merely writing dC/dt=0 or observing sampled small residuals is not a proof for the full coupled system. Energy or charges are not universal conserved scalars in an arbitrary driven/geometric model; they must follow from the actual symmetry and exchange structure.

**Candidate action architecture, still an input.** A schematic constrained ansatz may be written

$$
S=S_{\mathrm{info}}+
\int dV_g\,\operatorname{Tr}[\Lambda(K-F_P(T,\rho,g))]
+\frac{1}{2\kappa}\int dV_g\,R+S_{\mathrm{int}}.
$$

The operator pairing, measure, normalization/modular constraints, matter terms, boundary terms and all variations must be defined. The displayed Einstein–Hilbert term supplies curvature dynamics by postulate; it is not informational emergence. An unspecified interaction density is not an equation or a closure proof. Appendix M's constrained-variation and stress corrections continue to apply. T6A–T6C and T7 remain open physical programs.

### O.7. Verification scope and promotion rules

[[CONTRACT:Documented finite-fixture checks; no physical model, contraction constant or metric PDE is inferred from numerical success.]]

The edition-local `verify_reference_coupling.py` supplies a reproducible qubit maximum-entropy check; a three-fixed-point counterexample to the original L2 inference; a one-step-versus-joint equilibrium counterexample; a valid small-gain feedback fixture; parameter sensitivity; nonnormal stability and alignment-degeneracy counterexamples; noncommuting Gibbs differentiation; relaxation compatibility failure; and a finite feedback ODE check. Matrix/unitary, scalar root and integration tolerances are recorded. These fixtures are intentionally chosen mathematical examples, not a derived matter-to-reference model or a calibration on real data.

T4F-L1 is a proved construction for specified constraints. Corrected T4F-L2–L3 and T6A-L1 are conditional theorems whose actual physical hypotheses remain to be supplied. The reference policy, admissible classes, physical generator and metric equations are not removed as assumptions. Existing T1–T8 and HA/F statuses, the active variance-only protocol and the empirical eligibility/freeze gates are unchanged.

