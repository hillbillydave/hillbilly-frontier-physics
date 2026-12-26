# Equation and derivation audit

**Paper:** David E. Blackwell & Ian Beardsley, *Informational Geometry, the 2π-Hz Resonance, and Warp-Drive Dynamics Without Exotic Matter* (2026). **Audited version:** [10.5281/zenodo.19864167](https://doi.org/10.5281/zenodo.19864167), published April 28, 2026; 30 PDF pages. This audit does not substitute a later version of the paper.

## Bottom line

The displayed force definition, the associated Planck-force identity, and the analytic solutions of the prescribed harmonic oscillators check out. The claimed derivation of that oscillator from informational curvature does not follow from the metric actually supplied: its informational factor is flat. The radius signature, oscillator normalization, action variation, dimensional reduction and Appendix-B numerical chain contain independent discrepancies.

These findings concern the specified equations and claims, not every possible completion of an informational-geometric theory. In particular, this audit is **not** a general impossibility proof for modified gravity or warp metrics.

## Deliverables and verification status

- `equation_audit.ipynb` — self-contained, executed notebook with SymPy derivations, dimensional bookkeeping, explicit connections/Ricci tensors, independent ODE integration, limits, a nearby curved metric and Z3 checks.
- `formal_checks.smt2` — eight restricted real-arithmetic verification/counterexample queries, checked with Z3 5.4.1. Expected outcomes: `unsat, sat, unsat, unsat, unsat, unsat, unsat, sat`.

**Execution:** all 50 audit assertions passed. This means the audit reproduced its stated findings, including contradictions; it does **not** mean 50 claims in the paper were validated. The notebook contains 37 symbolic checks, two dimensional checks, three numerical assertions and eight SMT assertions.

**Formalization limit:** Lean, Coq and Isabelle were not installed. Z3 checks explicit algebraic obligations, not differential geometry or the physical theory in a proof-assistant kernel. The nearby curvature and nonlinear-stability extensions below fulfill the alternative of extending a result to a nearby case. Energy conservation is checked symbolically; the continuity/existence argument connecting an energy barrier to bounded motion is stated analytically, not claimed as a Lean theorem.

**Source handling:** the entire paper, including Appendices A and B and the plot on page 30, was inspected. Critical equations were checked against page images. The source PDF has malformed/run-together inline fractions; fractional reconstructions below are explicitly identified and use the interpretation most favorable to the surrounding argument and numbers. Source MD5: `5c19cbc616c308dad28d23c8cc48bca1`; SHA-256: `533dd7c5444811b6883ced969f9ec8900955b117ee6a28e3e4fe07cefd792b85`; size: 572,486 bytes.

## Equation inventory

| Source | Mathematical role | Audit result / notebook section |
|---|---|---|
| (1)–(3), pp. 5–6 | Force definition and Planck identity | Displayed definition and identity pass; prose changes the force by a factor of c². §§1–2 |
| (4), pp. 6–7 | ω₀ = 2π/τ₀ | Consistent definition of a 1-Hz period for τ₀ = 1 s, not a derived eigenvalue. §1 |
| (5)–(7), pp. 7–8 | Metric postulate, geodesic equation, covariant acceleration | Geodesic formula is standard for an affine parameter; metric alone specifies no oscillator. §§4–5 |
| (8)–(10), pp. 9–10 | Orthogonal radius and informational coordinate | Norm sign conflicts with stated signature. §3 |
| (11)–(15), pp. 10–12 | Extended interval, harmonic potential, frequency matching | Units, curvature origin and mass–length matching do not agree. §§2, 4–5 |
| (16)–(19), pp. 12–14 | Warp metric, shift functional and second oscillator | ADM shift sign passes; universal mode degeneracy is an additional assumption. §6 |
| (20)–(22), pp. 14–15 | Physical and total proper time | Positive information addition conflicts with the one-time product metric in A.1. §9 |
| (23), §§7.2–7.3, pp. 16–17 | Radius-field action, constraint and field equations | Relative multiplier sign error; fixed norm removes the radial scalar mode. §7 |
| (A.1)–(A.5), pp. 22–23 | Product geometry and projected Einstein tensor | Exact product identity is valid, but the stated flat factor gives zero induced source. §4 |
| (A.6)–(A.12), pp. 23–24 | Effective density and WEC/NEC claims | Claimed curvature, averaging, NEC inference and WEC restoration are not established. §8 |
| (A.13), pp. 24–25 | Kaluza–Klein/Maxwell analogy | Claimed Maxwell SEC violation is contradicted by the local Maxwell tensor calculation. §14 |
| (B.1)–(B.5), pp. 25–27 | Prescribed oscillator solutions and initial data | Analytic solutions pass; independent ODE integration agrees. §10 |
| (B.6)–(B.7), p. 28 | Density and its mean | Averaging factor 1/2 passes under intended fractional parsing; units, energy/mass-density label and reported magnitude do not. §11 |
| (B.8)–(B.9), pp. 28–29 | Duffing extension | Needs kinetic normalization and an energy condition for arbitrary initial velocities. §12 |
| (B.10)–(B.11), p. 29 | Claimed self-consistent coupling | Differential/rate mismatch and cancellation of velocity prevent the stated inference. §11 |

## Discrepancy list

Each entry distinguishes a demonstrated discrepancy from an inference requiring extra assumptions. All page numbers below refer to PDF pages.

### D01 — The force changes by c² between the display and prose

**Location:** abstract, introduction, Eq. (1), and paragraph following Eq. (3), pp. 1, 3, 5–6. **Type:** factor and dimensions. **Impact:** major. **Confidence:** high.

The displayed Eq. (1) is

\[
F_n=\frac{h}{c\tau_0^2},
\]

which has force units and gives **2.2102190943 × 10⁻⁴² N** at τ₀ = 1 s, agreeing with Eq. (2). The abstract and prose use **hc/τ₀²** instead. That expression is larger by c² and has dimensions kg·m³·s⁻⁴, not force.

Using the displayed definition,

\[
\frac{F_n}{c^4/G}\frac{\tau_0^2}{\hbar G/c^5}
=\frac{h}{\hbar}=2\pi.
\]

Using the prose definition gives **2πc²**, not a dimensionless 2π. The subsequent prose cancellation of c² is invalid. Its isolated expression for τ₀²/tP² also drops τ₀² before restoring it later.

**Fix:** use h/(cτ₀²) consistently and replace the entire Eq. (3) substitution with the three-factor cancellation above. Do not change the identity itself: with Eq. (1), it is correct. **Checks:** S01–S02, D01, F01.

### D02 — The identity does not select a resonance

**Location:** §§2.4, 3.5, 4.5 and conclusion, pp. 6–7, 9, 11–12, 19–20. **Type:** missing derivation. **Impact:** major. **Confidence:** high for the stated equations.

The identity cancels τ₀ completely. It is an algebraic consequence of using h and ℏ in the definitions, with no dynamical variable, boundary condition or spectral operator. Choosing τ₀ = 1 s gives ω₀ = 2π rad/s and f₀ = 1 Hz; it does not prove that a physical mode has that frequency. The title's “2π-Hz” wording mixes angular and cyclic frequency, although Eq. (4) and the text on p. 7 correctly distinguish them.

**Fix:** label ω₀ = 2π/τ₀ as a target/matching assumption until a specified metric, background geodesic and mode operator produce it independently. Write “2π rad/s (1 Hz)” throughout. **Checks:** §1 and S32–S36.

### D03 — The spacelike-radius norm has the wrong sign

**Location:** Eqs. (8)–(10), p. 9–10; constraint in Eq. (23), pp. 16–17. **Type:** sign. **Impact:** major. **Confidence:** high.

The paper says: “The negative sign arises because Rμ is spacelike in a metric with signature (−, +, +, +).” With that signature, a spacelike vector instead has **R² > 0**. In an observer rest frame, R·u = 0 gives R⁰ = 0 and R² = |R⃗|². Thus −R² = rᵢ² is impossible for a nonzero real radius; F(x) = √(−x) is not real on those spacelike norms. The action's R² = −ℓ₀² constraint is timelike, not spacelike.

**Fix:** retaining the stated signature, use R² = rᵢ² and F(x) = √x, and change the constraint to λ(R² − ℓ₀²). If a different signature is intended, change the metric and all related signs consistently instead. **Checks:** S03–S05, F06.

### D04 — The supplied metric has no informational curvature or restoring force

**Location:** Eq. (11), Eq. (18), §4.4 and Appendix A.1–A.3, pp. 10–14, 22–23. **Type:** missing geometric step / contradiction within the ansatz. **Impact:** major. **Confidence:** high.

For the actual supplied constant informational metric

\[
\gamma_{ab}=\operatorname{diag}(\ell^2,\Lambda^2),
\]

all internal Christoffel symbols, Riemann components and Ricci components vanish. The direct product has no mixed curvature. Its internal geodesic equations are Ïᵃ = 0, not Ïᵃ + ω₀²Iᵃ = 0. Evaluating flat-metric coordinates along sinusoidal paths cannot produce the nonzero scalar in (A.7).

A one-dimensional informational factor is also intrinsically flat even if its single coefficient depends on its coordinate. Nonzero Jacobi curvature requires an actual two-plane and an explicit metric/connection structure, not merely a “curvature in the I_R direction.”

**Fix:** either present the oscillators as an added effective potential model, or supply a non-product/curved metric and derive its Jacobi operator along a specified geodesic. Remove (A.7) as a result of the stated constant product metric. The nearby curved example below illustrates the missing calculation without claiming to repair the physical theory. **Checks:** S06–S08, S32–S36.

### D05 — Interval dimensions and proper-time signs are inconsistent

**Location:** Eq. (11), Eqs. (18), (20)–(22), and (A.1), pp. 10, 13–15, 22. **Type:** units, sign and signature. **Impact:** major. **Confidence:** high under the paper's explicit coordinate assignments.

The paper sets I_R = rᵢ, calls ℓ a length, and adds ℓ²(dI_R)² to dτ². These terms have dimensions L⁴ and T² respectively. If I_R is made dimensionless instead, a length coefficient requires 1/c² to contribute to time squared.

There is a separate sign problem. For the one-time product metric in (A.1),

\[
ds_{ext}^2=ds_{phys}^2+d\sigma_{info}^2
\quad\Rightarrow\quad
d\tau_{ext}^2=d\tau_{phys}^2-\frac{d\sigma_{info}^2}{c^2}.
\]

Eq. (22) uses a positive addition. Interpreted as a proper time induced by an extended metric, that would give the informational directions negative metric signs rather than the positive signs in (A.1).

**Fix:** specify coordinate dimensions and one extended metric signature first; derive all proper-time formulas from that metric. A different signature is a different causal model, not a harmless notational change. **Checks:** §2 and §9, F03.

### D06 — The frequency and mass–length matching lose factors of ℓ and c

**Location:** §§4.4–4.5, Eqs. (13)–(15), pp. 11–12. **Type:** normalization, factors and units. **Impact:** major. **Confidence:** high.

The text states ω₀² = k/(ℓm_eff) and k = F_n/ℓ. These imply

\[
\ell^2m_{eff}=\frac{F_n}{\omega_0^2},
\]

not the intended ℓm_eff = F_n/ω₀² in Eq. (14). The ℓ²m_eff relation itself has incompatible SI dimensions if m_eff is a mass and ℓ a length. If the affine kinetic action were chosen with coefficient m_eff times the stated metric, its kinetic coefficient would be m_effℓ², not m_effℓ. The paper does not specify a consistent kinetic normalization that resolves these alternatives.

In a separately repaired conventional radial oscillator, L = m_eff q̇²/2 − kq²/2 and k = F_n/ℓ give

\[
\ell m_{eff}=\frac{F_n}{\omega_0^2}
=\frac{h}{4\pi^2c}
=5.5985503686\times10^{-44}\ \mathrm{kg\,m}.
\]

The intended printed hc/(4π²) evaluates to **5.0317261372 × 10⁻²⁷ J·m**, close to the paper's rounded number but not in kg·m. It differs from the repaired mass–length product by c². Neither hc nor ℓm_eff has the dimensions of angular momentum claimed on p. 12.

**Fix:** write the reduced Lagrangian with its dimensional kinetic coefficient before matching k and ω. Then rederive (14)–(15); do not transplant the repaired conventional oscillator's relation into the metric model without specifying its normalization. **Checks:** S09–S12, D02.

### D07 — Equal radius and shift frequencies are assumed, not derived

**Location:** Eqs. (17)–(19) and §5.5, pp. 13–14. **Type:** missing spectral derivation. **Impact:** major. **Confidence:** high for the supplied formulas.

A generic pair of modes obeys det(K − ω²M) = 0. Separate coordinates or curvature eigenvalues need not be degenerate. The paper defines no functional I_B[Nⁱ], kinetic/stiffness matrices, or symmetry imposing a common frequency. Mapping an arbitrary shift-vector field to one scalar also discards information unless a restricted profile family is specified.

**Fix:** define a finite-dimensional shift-profile ansatz and derive M and K. If both modes are assigned ω₀ by construction, state that degeneracy as an assumption. **Check:** §6.

### D08 — The multiplier sign in the field equation differs from the action

**Location:** Eq. (23) and §7.2, pp. 16–17. **Type:** sign. **Impact:** major. **Confidence:** high.

Varying the printed kinetic and constraint terms at fixed metric gives

\[
\delta S_R=\int\sqrt{-g}\,\bigl[-F_n^2\Box R^\nu+2\lambda R^\nu\bigr]\delta R_\nu,
\]

up to the boundary term. Equivalently, F_n²□Rᵛ − 2λRᵛ = 0. The paper writes F_n²□Rᵛ + 2λRᵛ = 0. An overall sign multiplication does not fix that relative sign.

**Fix:** change the field-equation multiplier sign, or change the multiplier sign in the action as well. A redefinition λ → −λ must be made consistently in both. **Check:** S15, including an independent flat one-component variation.

### D09 — Fixed norm removes the scalar radius mode rather than generating its potential

**Location:** Eq. (23), §7.3, pp. 16–17. **Type:** invalid reduction. **Impact:** major. **Confidence:** high.

The exact constraint fixes R² = −ℓ₀² (or +ℓ₀² after the signature repair). Consequently I_R = F(R²) is constant on the constraint surface. It cannot have the claimed nonzero harmonic radial perturbation. A fixed norm still permits orientation dynamics, but these are not captured by F(R²).

For example, after the spacelike-sign repair, R = (0, ℓ₀ cosθ, ℓ₀ sinθ, 0) has constant norm but nonzero vector kinetic term. Its reduced time kinetic term under the printed kinetic sign is −F_n²ℓ₀²θ̇²/2. This is a negative-kinetic-energy warning; a full constrained gravity Hamiltonian analysis was not performed.

**Fix:** if a radial degree of freedom is intended, replace the exact fixed-norm constraint by a specified finite-stiffness potential and derive the surviving modes. Do not identify the full vector kinetic action with a norm-only scalar action. **Checks:** S05, S16–S17.

### D10 — The product projection cannot supply the claimed warp source

**Location:** (A.1)–(A.5), pp. 22–23. **Type:** unsupported dimensional-reduction step. **Impact:** major. **Confidence:** high at the stated product order.

For an exact direct product, the displayed decomposition reduces to

\[
G^{ext}_{\mu\nu}=G^{(4)}_{\mu\nu}-\tfrac12g_{\mu\nu}R_{info},
\]

with K_μν = 0. Here R_info = 0 too. Thus the extended vacuum equations imply G⁽⁴⁾_μν = 0, not the nonzero effective source subsequently asserted. Even allowing a curved independent internal factor does not permit ignoring the internal vacuum equations: for the six-dimensional product, the two block traces require R₄ = R_info = 0 in vacuum.

The paper mentions unspecified next-order cross terms. Their effects cannot be computed without defining them; they cannot be invoked as a derived source with a known sign.

**Fix:** provide an explicit non-product metric/reduction and solve every independent block of the extended equations. Distinguish any effective projected source from the actual full stress tensor. **Checks:** §4, S06–S08.

### D11 — The leading curvature term does not average to negative density

**Location:** (A.7)–(A.8), p. 23. **Type:** averaging, sign and units. **Impact:** major. **Confidence:** high for the displayed leading term.

Under the charitable intended fractional reading, (A.7) is −(ω₀²/c²)S cos(2ω₀τ). Its average over a full period is zero. It does not produce the negative constant in (A.8). If the δI symbols instead denote time-varying perturbations rather than fixed amplitudes, the average is a different expression which must be specified; that ambiguity does not repair the zero curvature of the given metric.

Additionally, with K = 0 and a unit timelike u, (A.5) gives T(u,u) = −c⁴R_info/(16πG), so the timelike-contraction sign must be tracked explicitly. With ℓ, Λ lengths and dimensionless amplitudes, (ω²/c²)S is dimensionless, whereas Ricci scalar has inverse-length-squared dimensions.

**Fix:** derive R_info from a defined nonflat metric, contract the projected tensor using an explicitly normalized observer, and perform the period integral. Do not replace a cosine by a squared amplitude without a derivation. **Checks:** S18–S20, §2.

### D12 — Negative timelike energy does not establish NEC violation

**Location:** (A.9) and following statement, pp. 23–24. **Type:** invalid implication. **Impact:** major. **Confidence:** high.

A negative contraction for one timelike observer disproves WEC. It does not by itself disprove NEC. At the stated product order K = 0, the nonzero curvature term would be T_μν = Cg_μν, which has T(k,k) = 0 for every null k, even when T(u,u) < 0.

**Fix:** calculate T(k,k) for an explicitly null vector before claiming NEC violation. For the metric-proportional restricted term, state NEC saturation instead. **Checks:** S19–S20.

### D13 — Positive internal energy is not a proof of the extended WEC

**Location:** (A.10)–(A.12), p. 24. **Type:** invalid inequality / universal-quantifier gap. **Impact:** major. **Confidence:** high under the proposed block decomposition.

Negative plus nonnegative need not be nonnegative; −2 + 1 = −1 is a counterexample. More strongly, if the true full stress tensor is block diagonal as assumed in the displayed sum, a timelike base observer with zero internal velocity is still an allowed extended timelike observer. Its internal contribution is zero, so any negative spacetime-block energy persists. WEC must hold for all timelike observers, not one selected oscillating trajectory.

In addition, (A.3) imposes full extended vacuum. A true stress tensor obtained from those Einstein equations is zero. Identifying it with nonzero effective projected blocks requires a separate, explicit definition; an effective four-dimensional tensor is not automatically a block of a true higher-dimensional matter tensor.

**Fix:** specify the full tensor and prove its contraction for every allowed timelike tangent, with a consistent relation to the vacuum/effective descriptions. Remove the current WEC conclusion until that calculation is provided. **Checks:** F02, F07.

### D14 — The claimed kinetic energy omits its phase dependence

**Location:** (A.11), p. 24; positive density proxy in Appendix-B code, pp. 26–27 and plot p. 30. **Type:** missing phase / quantity mismatch. **Impact:** moderate, independent of D13. **Confidence:** high.

For q = A sinωτ, instantaneous oscillator kinetic energy is Mω²A² cos²ωτ/2. A phase-independent expression Mω²A²/2 is the total oscillator energy, not instantaneous kinetic energy; a time average would instead introduce another factor 1/2. The appendix does not specify a stress tensor that would independently yield the contraction in (A.11).

The plotting code uses a positive quantity proportional to δI_R², with amplitude 1 and arbitrary scaling. That is neither the negative density asserted later nor the B.2 radius amplitude 0.01. It is correctly only an illustrative proxy.

**Fix:** distinguish instantaneous kinetic energy, total energy, period averages and arbitrary plot proxies; derive any physical density from a defined stress tensor. **Check:** S21 and source code/figure inspection.

### D15 — Causality and no-CTC conclusions lack the required premises

**Location:** §6.4, p. 16; conclusion p. 20. **Type:** missing proof. **Impact:** major. **Confidence:** high as a statement about the supplied argument.

The paper says: “Local causality is preserved because the extended geodesic equation is hyperbolic in the full configuration space.” Geodesic equations are ODEs, not the field-system principal symbol needed for PDE hyperbolicity. Local speed bounds also do not prove global absence of closed timelike curves.

For the one-time positive-internal product in (A.1), a causal tangent satisfies g(u,u) + γ(v,v) ≤ 0 with γ(v,v) ≥ 0, hence g(u,u) ≤ 0. Its projection is locally causal. That algebra does not create a local superluminal shortcut. It does not rule out coordinate/global effective speeds in a nontrivial warp spacetime either.

**Fix:** specify a consistent signature, field-system principal symbol and global causal hypotheses; limit the current conclusion to the causal-projection inequality for the supplied product metric. **Check:** F03.

### D16 — Maxwell theory does not support the stated SEC analogy

**Location:** Appendix A.5, p. 25. **Type:** incorrect supporting example. **Impact:** moderate. **Confidence:** high for ordinary real Maxwell theory.

The paper says ordinary electromagnetic stress-energy “violates the strong energy condition for certain field configurations.” In a local orthonormal rest frame, ordinary four-dimensional Maxwell theory instead has T₀₀ = (|E|² + |B|²)/2 ≥ 0 and trace T = 0. Its SEC contraction equals its WEC contraction and is nonnegative for any timelike observer evaluated in its rest frame. Modified/nonminimal electromagnetism is not what the cited reduction states.

A Kaluza–Klein gauge sector also needs off-diagonal metric structure, absent from the displayed constant product metric.

**Fix:** remove the Maxwell SEC-violation claim and derive any proposed reduction using an explicit metric including its gauge/scalar components. **Check:** S37.

### D17 — Appendix-B coupling and density numbers do not reproduce

**Location:** B.2, (B.6)–(B.7), pp. 27–28. **Type:** dimensions, factors and numerical substitution. **Impact:** major. **Confidence:** high for the stated fractional interpretations.

1. **ℓ = c/(2πr_b):** with r_b a radius in metres, this has inverse-time dimensions, not length, despite its quoted value being labelled metres. A dimensional reference frequency or coordinate normalization is missing.
2. **B.2 prints Λ = c/(2πv_s):** at v_s = 0.1c this is 1.59154943, dimensionless, not 4.77 × 10⁸ m. B.5's intended c²/(ω₀v_s) reproduces the quoted length numerically, but is a different formula.
3. **m_eff:** substituting the quoted ℓ into the printed hc/(4π²ℓ) does reproduce 1.0545718 × 10⁻³⁴ numerically. Its assignment as kilograms inherits D06's dimensional error.
4. **B.7 intended mean:** with the quoted numerical couplings, ω₀ = 2π, A_R = 0.01 and A_B = 0.005,
   \[
   \frac{c^2\omega_0^2}{32\pi G}(\ell^2A_R^2+\Lambda^2A_B^2)
   =3.1300450264\times10^{39},
   \]
   not 1.2 × 10²⁸. This is about **2.608 × 10¹¹** times the stated value. It is only a raw numerical substitution: with lengths and dimensionless amplitudes its units are force, not mass density.
5. **Energy versus mass density:** B.6 labels the same coefficient used for ρc² in A.8 as ρ. If interpreted as an energy density and divided by c², the raw mean becomes 3.4826447740 × 10²², still not the reported value and still not a corrected physical prediction.
6. **Nuclear-density comparison:** at 0.1c, γ² = 1.010101. It cannot account for the roughly 5.17 × 10¹⁰ ratio between 1.2 × 10²⁸ and γ² times 2.3 × 10¹⁷.

The trigonometric averaging factor of 1/2 from intended B.6 to intended B.7 does pass; the above issues are separate.

**Fix:** define dimensional coordinates/couplings, distinguish ρ from ρc², and recompute the entire numerical chain after repairing the source geometry. Do not present the substituted numbers above as a corrected density prediction. **Checks:** §11, S28 and dimensional outputs in §2.

### D18 — The proposed Λ matching does not survive its own substitution

**Location:** (B.10)–(B.11), p. 29. **Type:** differential/rate mismatch, cancellation and limit. **Impact:** major. **Confidence:** high.

(B.10) compares Λ²(dI_B/dτ)² to v_s²dt²: a rate-squared is being compared to a squared displacement. If it is repaired to Λ²İ_B² ≈ v_s² at dt/dτ ≈ 1, and the stated İ_B ≈ ω₀v_s/c is used, nonzero v_s cancels and gives

\[
\Lambda\approx c/\omega_0,
\]

not c²/(ω₀v_s). At v_s = 0 the matching becomes 0 = 0 and determines no Λ. The intended B.11 scale diverges as v_s → 0 while Λİ_B remains c for nonzero v_s under its own rate assumption. That is not the advertised self-consistency relation. Retaining an explicit dt/dτ changes the matching and must be done consistently.

**Fix:** formulate the matching in either differentials or rates with one time parameter, retain all conversion factors, and state what, if anything, fixes the zero-velocity limit. **Check:** S27 and §11 limits.

### D19 — Duffing boundedness needs energy and kinetic normalization

**Location:** (B.8)–(B.9) and following paragraph, pp. 28–29. **Type:** missing normalization / conditional theorem. **Impact:** moderate to major depending on interpretation. **Confidence:** high.

With kinetic coefficient M, the quartic-potential coefficient enters the equation as λ_NL/M, not λ_NL. The equation is correct only with explicit unit kinetic normalization or a renamed coefficient. The relative nonlinear force is |λ_NL/M|A²/ω₀²; A² ≈ 10⁻⁴ alone does not control that ratio.

For softening, a turning-point amplitude A below √(ω₀²/|λ_NL/M|) gives a bounded central oscillation when the initial velocity at that amplitude is zero. If “amplitude” instead means only initial displacement, the condition is insufficient: in normalized units, q(0) = 0, q̇(0) = 1, ω₀² = |λ_NL/M| = 1 has energy 1/2 above the barrier 1/4 and escapes the central well. Numerical integration reaches q = 2 at t ≈ 2.08519.

**Fix:** state the normalization and use the energy-barrier criterion for general initial data, as derived below. Preserve the valid zero-velocity turning-amplitude case. **Checks:** S29–S31, N03, F04–F05, F08.

### D20 — Vanishing coupling is a singular metric limit without a specified reduction

**Location:** statement after Eq. (11), p. 10. **Type:** limiting-case qualification. **Impact:** moderate. **Confidence:** high for the displayed metric.

As ℓ → 0, detγ = ℓ²Λ² → 0. The extended metric becomes degenerate; its inverse and ordinary Levi-Civita construction no longer exist at ℓ = 0. With a chosen kinetic coefficient mℓ² and fixed positive stiffness, ω² = k/(mℓ²) also diverges rather than decoupling smoothly. Other stiffness scalings could change that behavior, but none is specified.

**Fix:** describe a dimensional truncation or a controlled scaling/low-energy reduction, rather than identifying the degenerate endpoint with an unchanged smooth extended geometry. **Check:** §5 limits.

## Results that do pass

- **Planck identity:** exact with the displayed Eq. (1), independent of τ₀.
- **Angular versus cyclic frequency:** ω₀ = 2π/τ₀ and f₀ = 1/τ₀ are consistent. At τ₀ = 1 s the period is 1 s.
- **ADM shift:** Nˣ = −v_sf follows from the stated warp-metric convention. A comoving passenger in the f = 1 interior has dτ = dt; unit lapse alone is not sufficient for arbitrary coordinate trajectories.
- **Conditional harmonic solution:** (B.4)–(B.5) satisfy (B.1)–(B.2) and their initial data exactly.
- **Independent integration:** DOP853 over 0–5 s, rtol = 10⁻¹¹ and atol = 10⁻¹³, agrees with the analytic position/velocity components to maximum absolute error **2.66 × 10⁻¹²**. Maximum relative normalized-energy drift is **6.17 × 10⁻¹¹**. This validates the assumed ODE implementation, not its geometric derivation or a warp solution.
- **Formal averaging:** under the intended fractional parsing of B.6, cos² and sin² contribute the expected factor 1/2 in B.7.
- **Hardening Duffing:** with positive quadratic stiffness and a nonnegative normalized quartic coefficient, conserved energy bounds displacement and velocity. Merely having a conservative variational system does not guarantee stability if the potential is not confining.

## Nearby extensions actually derived

### A. A metric with a genuine curvature-controlled frequency

This is an added example, not a metric provided in the paper. In a local Riemannian coordinate patch where its metric is nondegenerate, take

\[
ds^2=dq^2+\cos^2(\sqrt\kappa\,q)\,dz^2,\qquad\kappa>0.
\]

The notebook computes its connection and Ricci tensor, finding scalar curvature 2κ. The q-geodesic equation along the equatorial background q = 0, z = vτ has linearization

\[
\delta\ddot q+\kappa v^2\delta q=0.
\]

Thus ω² = κv². This calculation supplies the metric, background geodesic and affine normalization missing from the paper's claimed curvature-frequency bridge. Reproducing 2π/τ₀ still requires κv² = (2π/τ₀)² as an additional tuning. As κ → 0 the oscillator becomes a free separation. Replacing cosine by cosh gives negative curvature and the opposite linear stability sign. This local Riemannian construction makes no claim about Lorentzian warp transport or stress-energy conditions.

### B. Softening Duffing with arbitrary initial velocity

Let a = ω₀² > 0, g = |λ_NL/M| > 0, and

\[
E=\tfrac12\dot q^2+\tfrac12aq^2-\tfrac14gq^4,\qquad
q_*^2=a/g,\qquad E_*=a^2/(4g).
\]

The energy derivative vanishes exactly on q̈ + aq − gq³ = 0, and

\[
E_*-V(q)=\frac{(a-gq^2)^2}{4g}.
\]

If initially |q| < q_* and E < E_*, a continuous solution cannot reach |q| = q_* because the energy there is at least E_*. In fact the turning point below the barrier bounds the central motion and its velocity. Z3 verifies the boundary-exclusion polynomial after positive-denominator clearing. The conservation identity is checked by SymPy; the connecting continuity argument is analytic, not a claimed machine-checked ODE theorem.

At E = E_* there are separatrix trajectories and unstable equilibria, so the strict inequality matters. Above the barrier, a small initial displacement does not prevent escape. Numerical examples in the notebook also confirm the upward frequency shift for normalized hardening and downward shift for normalized softening at amplitude 0.2.

## Limits checked

| Limit / case | Result |
|---|---|
| τ₀ = 0.1, 1, 10 s | F_n scales as τ₀⁻²; ω₀ as τ₀⁻¹; the Planck identity is unchanged. |
| ω → 0 in the general oscillator solution | q₀ cosωt + (v₀/ω)sinωt → q₀ + v₀t. |
| Zero amplitude and velocity | Identically zero oscillator solution. |
| Negative linear stiffness | Exponential instability is possible despite conservative dynamics. |
| ℓ → 0 in the stated metric | Degenerate metric; with fixed stiffness and coefficient mℓ² the frequency diverges. |
| Flat informational product, any oscillatory coordinate path | Internal curvature remains exactly zero. |
| Internal velocity zero in a block stress model | Negative spacetime-block energy remains negative in the full contraction. |
| v_s → 0 in intended B.11 | Λ diverges; its assumed product Λİ_B remains c away from zero. Repaired rate matching fixes no scale at exactly zero. |
| Positive/zero/negative curvature in the nearby example | Oscillatory/free/exponentially separating transverse linear modes. |
| Hardening quartic → 0 | Numerical period tends to 2π in normalized units. |
| Softening E approaching E_* | Strict sub-barrier criterion cannot be extended unchanged to the separatrix. |

## Reproduction and trust boundaries

Run every cell in `equation_audit.ipynb` with Python 3 and SymPy, NumPy, SciPy, Matplotlib and z3-solver. The stored execution used Python 3.14.4, SymPy 1.14.0, NumPy 2.5.4, SciPy 1.18.1 and Z3 5.4.1. No uploaded simulation dataset, observational measurement or fitted physical parameter was used.

Run the standalone formal obligations with:

```sh
z3 co-scientist-outputs/informational-geometry-audit/formal_checks.smt2
```

The two `sat` results are intentional counterexamples. An `unknown` result is not a proof. SMT consistency checks trust Z3; the notebook also trusts SymPy for symbolic simplification. Numerical agreement checks are not proofs of global stability. The full metric variation, non-product dimensional reduction, well-posedness of a completed gravitational field system and global causality cannot be verified from unspecified terms and are not claimed as completed calculations here.
