# v4.5 — Corrected reference-selection and joint-coupling lemmas

**Author and Framework Developer: David E. Blackwell**  
ORCID: 0009-0001-8447-9113  
**Edition:** 20 November 2026.

## Delivered revision

The full **170-page** monograph integrates the proposed lemmas with their necessary repairs. **§12.14** summarizes T4F-L1–L3; **§15.2** distinguishes conditional finite evolution from the joint physical theorem. **Appendix O** supplies the detailed statements, proofs, counterexamples and T6A-L2–L7 obligation ledger. FC1, FC8 and the frontier commentary now link to these results.

The full PDF, editable Word, Markdown master and standalone LaTeX are supplied. There are seven parts, 25 chapters and 15 appendices. Earlier editions remain unchanged. No full research/code ZIP was created.

## What can be established

| Proposed result | Corrected status |
|---|---|
| T4F-L1 reference construction | **Proven mathematical construction** for a fixed finite Hermitian constraint policy with a strictly positive feasible state. It does not select the physical policy. |
| T4F-L2 fixed point | **Conditional theorem after repair.** The submitted Lipschitz assumptions do not imply its claim. Correct results require the right argument bounds, a complete invariant domain, and a separate coupled construction for a joint equilibrium. |
| T4F-L3 stability | **Conditional theorem after repair.** Use the full parameter-dependent composite map, appropriate local/uniform regularity, and nondegeneracy for alignment consequences. |
| T6A-L1 local existence | **Conditional finite-dimensional ODE theorem** for explicitly supplied locally Lipschitz laws, with a reset-trajectory positivity proof. Not a continuum metric/PDE or physical closure theorem. |
| T6A-L2–L7 | **Open physical obligations**, with separately identified finite-model or kinematic components. |

These apply standard entropy/variational, contraction, implicit-function and ODE methods. Their framework labels do not claim invention of those methods or a new physical selection principle.

## 1. T4F-L1: repair the compactness argument

The strict-positive feasible set Ω is generally **not closed**. The corrected proof maximizes entropy on its compact semidefinite closure, then uses a strictly feasible state to prove that a singular maximizer would gain entropy under a small feasible mixing perturbation. The unique maximizer is therefore full rank and also maximizes over Ω.

The proof then derives the multiplier form from stationarity on the affine tangent space. Redundant constraints can give nonunique multipliers; the normalized state remains unique. A unique K requires an identity convention. K_can=−logσ is canonical, while a traceless representative is useful for linear relaxation.

**Important limits:**

- Existence of some coarse-graining/observables does not specify which policy nature uses. The actual observables, constraint values and selection rule must be fixed.
- Trace-only constraints yield σ=I/d and scalar K, with zero modular variance: existence does not guarantee a useful reduction geometry.
- Informationally complete constraints copied from ρ force σ=ρ and erase the relative-entropy contrast: existence does not remove the freedom to choose an uninformative policy.
- Approaching a feasibility boundary can make −logσ unbounded. No uniform continuity/Lipschitz result follows from pointwise existence alone.

Thus “removal of arbitrary reference choice” is narrowed to uniqueness **within the specified constraint policy**, not physical reference selection.

## 2. T4F-L2: the submitted proof uses the wrong variable

The proposed composite G(K)=F(T,U(ρ₀,K,T)) varies K. A bound on U in ρ at fixed K does not bound that dependence.

A checked counterexample uses F(ρ)=Tr(ρZ)Z and U(ρ,kZ)=[I+tanh(2k)Z]/2. U is independent of ρ, so the proposed product is **L_F L_U=0**, yet G(k)=tanh(2k) has three fixed points:

**−0.9575040241, 0, +0.9575040241.**

The output states are full rank, and F can itself be realized by a specified maximum-entropy constraint policy.

The corrected one-step theorem uses **q=L_F L_U,K<1** on a complete invariant operator domain. It gives a unique fixed point for that frozen-input update. It does not by itself give a joint state/reference equilibrium.

For actual state feedback H(ρ)=U(ρ,F(T,ρ),T), the corrected sufficient small-gain condition is **a+bc<1**, with separate state and operator Lipschitz bounds and an invariant complete state domain. That theorem gives both joint fixed-point equations. The verifier includes a valid q=0.26 feedback fixture and a counterexample showing why a one-step fixed point is not enough.

A failed sufficient contraction test is inconclusive, not proof of physical instability or multiple equilibria.

## 3. T4F-L3: finite sensitivity and guarded corollaries

For the direct evaluation K=F(T,ρ) with independently supplied ρ, the proposed Lipschitz assumption on F already gives a continuity bound. That is distinct from the stability of a self-consistent equilibrium. The corrected equilibrium finite perturbation bound is derived from uniform contraction and parameter control of the **full composite G**. The differentiable formula uses the implicit-function derivative, not an exact finite linearization without remainder.

The alignment corollary now requires:

- consistent recomputation of σ(K);
- fixed or appropriately Lipschitz source/representation;
- positive lower bounds on both covariance variances;
- an additional positive alignment floor when forming η=(1−r²)/r².

“Any M” was too broad: M=I has undefined normalized alignment. With M=Z, K₁=εZ and K₂=εX give scores 1 and 0 even though their distance tends to zero; the missing variance floor causes this failure.

The entropy consequence retains the **commuting weak-static limit**, not a general finite-source equality Δ_ss/D_red=η. Scalar-zero and moving-reference restrictions remain explicit.

The condition ||DG||≥1 is not equivalent to absence of a stable fixed point. The verifier includes a stable nonnormal linear map with operator norm greater than one.

## 4. T6A: what the candidate evolution does and does not preserve

The Gibbs Fréchet time derivative is an **exact tangent identity**, including noncommuting perturbations.

However, relaxing K toward F does not generally preserve the algebraic constraint K=F(T,ρ,g). For E=K−F along the trajectory,

**Ė=−α_K E−dF/dt.**

A moving target generates error even from E(0)=0. Exact compatibility needs the chain rule, a justified algebraic elimination, or a separately solved implicit enforcement system. A constant target also does not freeze an initially different reference.

For the relaxation ansatz, the finite ODE theorem explicitly uses a **traceless linear gauge**. Linear relaxation between canonical −logσ operators does not preserve their nonlinear partition-one gauge.

The specified finite reset model has a local solution and a positive variation-of-constants representation. Full-rank initial states obey an explicit lower bound. But a state-dependent feedback map need not be affine, so pointwise GKSL notation does not make the full initial-state-to-solution map a linear CPTP channel.

A C² spacetime metric and unspecified local coefficient functions do not supply a continuum initial-boundary-value theorem. Matter dynamics, metric phase variables, gauge, function spaces, physical constraints and their propagation remain to be constructed. An inserted Einstein–Hilbert action term remains postulated curvature dynamics.

The entropy split can be reapplied **instantaneously** with the current matched Gibbs projection. That does not establish fixed-family invariance or dynamical closure: the evolving scalar has additional reference and variance derivatives.

## 5. Evidence and preservation

- **38 new synthetic/component checks** pass, including counterexamples. A passing counterexample check supports rejecting the overbroad inference, not validating it.
- Retained **32 theorem**, **24 source-map**, **61 reconciliation** and **22 restoration/component** suites rerun within their earlier scopes.
- All **338** v4.4 display blocks remain verbatim and in order; v4.5 has **357** display blocks.
- All **32** legacy numbered equations, prior scope contracts and bibliography entries remain unchanged.
- All **269** scoped sections pass the seven-field contract check.
- The frontier register now has **99** records: 14 Proven Theorem, 6 Conditional Theorem, 21 Tracked Assumption, 7 Robustness Program, 31 Open Theorem Program and 20 Falsification Program. Umbrella/component entries are not independent-result counts.
- Word schema validation passes with **888 native mathematical objects**, including 357 displays.
- Standalone LaTeX parses; **it was not compiled**. The PDF was generated independently using static mathematical SVG. No page-by-page visual certification is claimed.

The active Chapter 22 and standalone variance-only draft template are unchanged. No reserved measurement bodies or held-out outcomes were opened; no eligibility declarations, thresholds, registrations, physical predictions or empirical replication were manufactured.

**v4.5 Markdown SHA-256:** `3877df40df32446955b9e122c380c06e08fbe0ed36fc5b5a4ba83ebaa3061681`.

## Bottom line

There is a valid maximum-entropy construction and useful corrected conditional fixed-point, sensitivity and finite-evolution mathematics here. The submitted statements do not establish physical reference selection or a self-consistent informational spacetime theory as written. Those parent T4F/T6/T7 programs remain open, with the missing assumptions and compatibility conditions now explicit.
