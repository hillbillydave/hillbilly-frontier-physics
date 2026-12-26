# Informational Coordinates and a 1-Hz Effective Bubble-Mode Model

## Corrected mathematical core and replacement text

**Status:** proposed technical revision of the framework in Blackwell & Beardsley (2026), DOI [10.5281/zenodo.19864167](https://doi.org/10.5281/zenodo.19864167). This is a new revision document, not a modification of the published PDF and not a claim that the authors have adopted these changes. The original audit is preserved.

**What is repaired:** the force definition, signature, dimensions, oscillator normalization, variational sign, mode analysis and nonlinear stability conditions. The curvature issue is addressed with an explicitly new auxiliary metric, not by pretending that the original flat metric is curved.

**What is withdrawn:** the current derivations of exotic-matter elimination, physical faster-than-light transport, a universal curvature-predicted 1-Hz frequency, projected negative mass density and global causality guarantees. These conclusions cannot be retained merely by correcting algebra. The result below is a consistent effective-mechanics model and geometric representation; completing a gravitational theory remains separate work.

The companion `corrected_model.ipynb` executes **36 checks** of this replacement, including dimensional consistency, exact variations, normal-mode roots, actual connection/curvature calculations and independent ODE integration. Passing these checks establishes the stated mathematical identities and numerical consistency, not physical realization.

## Replacement abstract

We formulate a dimensionally consistent effective model for radius and velocity-profile coordinates motivated by informational descriptions of bubble geometry. The force scale is defined as F_n = h/(cτ₀²), for which the Planck-force identity reduces exactly to h/ℏ = 2π. This identity does not independently determine a dynamical resonance. A positive-inertia two-coordinate action is introduced, and a radius-mode frequency of 1 Hz is imposed through an explicit matching assumption at τ₀ = 1 s. The resulting mass–length relation is mℓ_match = h/(4π²c). We derive the coupled normal-mode spectrum and conditions for bounded conservative motion. We also construct an auxiliary Lorentzian metric whose transverse null-geodesic equations reproduce the uncoupled linear oscillators. This geometric representation requires an additional metric choice and does not establish that the original informational product metric has nonzero curvature. The construction does not yet supply a self-consistent gravitational source for a warp geometry or demonstrate removal of energy-condition violations.

## 1. Conventions and invariant definitions

Use physical spacetime signature (−,+,+,+), with ds_phys² = g_μν dx^μ dx^ν and dτ_phys² = −ds_phys²/c² for timelike curves. Coordinates and constants retain SI dimensions; natural-unit conversions are not implicit.

Define

\[
F_n=\frac{h}{c\tau_0^2},\qquad
F_P=\frac{c^4}{G},\qquad
t_P^2=\frac{\hbar G}{c^5},\qquad
\hbar=\frac{h}{2\pi}. \tag{R1}
\]

Then

\[
\frac{F_n}{F_P}\frac{\tau_0^2}{t_P^2}
=\frac{h}{c\tau_0^2}\frac{G}{c^4}
\frac{\tau_0^2c^5}{\hbar G}
=2\pi. \tag{R2}
\]

At τ₀ = 1 s, F_n = 2.2102190943 × 10⁻⁴² N. The replacement must use h/(cτ₀²) throughout, including the abstract and introductory prose.

We define a target frequency

\[
\Omega_0=\frac{2\pi}{\tau_0},\qquad f_0=\frac1{\tau_0}. \tag{R3}
\]

Thus Ω₀ = 2π rad/s and f₀ = 1 Hz when τ₀ = 1 s. Equation (R2) contains no spectral equation and does not predict (R3) as a physical eigenfrequency. Write “1 Hz” or “2π rad/s,” not “2π Hz.”

## 2. A real, variable radius and an explicit shift-profile ansatz

Let u² = −c² and choose a unit spacelike direction n with n² = 1 and n·u = 0. Write

\[
R^\mu=(r_0+q)n^\mu,\qquad
R^\mu R_\mu=(r_0+q)^2,\qquad
I_R=\sqrt{R^\mu R_\mu}=r_0+q>0. \tag{R4}
\]

Here r₀ > 0 is the equilibrium radius, and q is a length-valued radial perturbation. An exact constraint fixing R² = r₀² would remove q; it is therefore **not imposed** in the radial model. Radius confinement is supplied by a finite potential instead.

To avoid replacing an arbitrary shift field by an undefined scalar functional, restrict attention to a chosen smooth profile family. For example, define

\[
N^x(\mathbf x,\tau)
=-[v_{s0}+v_*b(\tau)]\,
f\!\left(\frac{r_s}{r_0+q(\tau)}\right),
\qquad N^y=N^z=0, \tag{R5}
\]

where f(0) = 1 and f tends to zero outside the profile, r_s is distance from its center, v_* > 0 is a velocity normalization and b is dimensionless. On this restricted family,

\[
b(\tau)=\frac{-N^x(\mathbf x_s,\tau)-v_{s0}}{v_*}. \tag{R6}
\]

This defines the descriptor rather than asserting that a single scalar retains all information in a general vector field. The profile family and effective coefficients below are **new modeling choices**. The center trajectory and gravitational constraints are not solved by prescribing (R5).

For the original ADM convention, ds² = −c²dt² + (dx + Nˣdt)² + dy² + dz², the negative shift sign is retained. A comoving passenger in a unit-profile interior has dτ = dt. Unit lapse alone does not establish that clock relation for other coordinate trajectories.

## 3. An explicit positive-inertia effective action

Let τ be the mechanical evolution parameter, chosen to coincide with a reference observer's physical proper time in the fixed-background reduction. This does not identify τ with the proper time of an auxiliary null geodesic introduced later.

Choose the finite-dimensional action

\[
S_{eff}=\int d\tau\left[
\frac m2\dot q^2+\frac J2\dot b^2-V(q,b)
\right],\qquad m>0,\quad J>0, \tag{R7}
\]

with

\[
V=\frac k2q^2+\frac{J\Omega_B^2}{2}b^2
+\chi qb+\frac\alpha4q^4+\frac\beta4b^4. \tag{R8}
\]

This is a reduced effective action. It is not claimed to follow from the original fixed-norm vector action, and it is not a complete gravitational action.

| Quantity | Meaning | SI dimensions |
|---|---|---|
| q | radial displacement | m |
| b | normalized shift-profile displacement | 1 |
| m | radial effective inertia | kg |
| J | inertia of the dimensionless profile coordinate | kg·m² |
| k | radial stiffness | N/m |
| Ω_B | uncoupled profile angular frequency | s⁻¹ |
| χ | bilinear coupling coefficient | N |
| α | radial quartic coefficient | J/m⁴ |
| β | profile quartic coefficient | J |
| ℓ_match | mechanical matching length, introduced below | m |

All terms in the integrand have energy units. The Euler–Lagrange equations are

\[
m\ddot q+kq+\chi b+\alpha q^3=0,\qquad
J\ddot b+J\Omega_B^2b+\chi q+\beta b^3=0. \tag{R9}
\]

In normalized form the cubic coefficients are α/m and β/J. A potential coefficient cannot be reused as an acceleration coefficient without dividing by the appropriate inertia.

The conserved mechanical energy is

\[
E=\frac m2\dot q^2+\frac J2\dot b^2+V(q,b). \tag{R10}
\]

The notebook verifies dE/dτ = 0 on the equations of motion. This energy is measured in joules. It is not a local gravitational energy density or a proof of a spacetime energy condition.

## 4. Corrected frequency matching and spectrum

Introduce ℓ_match as a mechanical matching length, **distinct from an informational metric coefficient**. Set

\[
k=\frac{F_n}{\ell_{match}},\qquad
\Omega_R^2=\frac{k}{m}. \tag{R11}
\]

If Ω_R is matched to the chosen Ω₀ = 2π/τ₀, then

\[
m\ell_{match}=\frac{F_n}{\Omega_0^2}
=\frac{h}{4\pi^2c}
=5.5985503686\times10^{-44}\ \mathrm{kg\,m}. \tag{R12}
\]

The expression hc/(4π²) is not used: it has energy-times-length dimensions and differs by c² from the corrected mass–length relation. No extra factor of ℓ_match is placed in the inertia denominator.

At linear order the matrices are

\[
\mathsf M=\begin{pmatrix}m&0\\0&J\end{pmatrix},\qquad
\mathsf K=\begin{pmatrix}k&\chi\\\chi&J\Omega_B^2\end{pmatrix}. \tag{R13}
\]

Solving det(𝕂 − ω²𝕄) = 0 yields

\[
\omega_\pm^2=\frac{\Omega_R^2+\Omega_B^2
\pm\sqrt{(\Omega_R^2-\Omega_B^2)^2+4\chi^2/(mJ)}}2. \tag{R14}
\]

Equal radius and profile frequencies are obtained only after an additional choice Ω_B = Ω_R and χ = 0. They are not a universal consequence of informational coordinates. Nonzero coupling generally splits the frequencies.

For example, with Ω_B = Ω_R = 2π rad/s and χ/√(mJ) = 0.1Ω_R², the two frequencies are approximately **0.948683 Hz and 1.048809 Hz**, not two exactly degenerate 1-Hz modes.

## 5. Boundedness, nonlinear normalization and radius positivity

Assume

\[
k>0,\qquad\Omega_B^2>0,\qquad
\chi^2<kJ\Omega_B^2,\qquad\alpha,\beta\geq0. \tag{R15}
\]

The quadratic potential is positive definite. Completing the square gives

\[
V_2=\frac{J\Omega_B^2}{2}
\left(b+\frac{\chi q}{J\Omega_B^2}\right)^2
+\frac12\left(k-\frac{\chi^2}{J\Omega_B^2}\right)q^2. \tag{R16}
\]

Conservation of the coercive energy bounds both coordinates and both velocities. Since the finite-dimensional polynomial vector field is smooth, bounded trajectories extend for all finite times. This is a statement about (R9), not about nonlinear stability of a spacetime or a warp-bubble field solution.

For the geometric radius to remain positive, impose the sufficient initial-energy restriction

\[
E(0)<\frac12\left(k-\frac{\chi^2}{J\Omega_B^2}\right)r_0^2. \tag{R17}
\]

Equations (R10) and (R16) then imply |q| < r₀ throughout the motion.

For an uncoupled **softening** radial mode, α < 0, the hardening boundedness statement above is replaced by a central-well condition. The potential is kq²/2 − |α|q⁴/4, with

\[
q_*^2=k/|\alpha|,\qquad E_*=k^2/(4|\alpha|). \tag{R18}
\]

Initial data with |q(0)| < q_* and radial energy below E_* remain inside the central well. A small initial displacement alone is insufficient if the initial velocity can cross the energy barrier. The relative cubic force at a turning amplitude A is |α|A²/k, not A² alone. The separatrix E = E_* is excluded from the strict sub-barrier result.

## 6. Optional geometric representation with actual nonzero tidal curvature

### 6.1 New auxiliary metric

The constant informational product metric in the original paper is flat in its informational directions and cannot supply the claimed restoring curvature. A geometric representation can nevertheless be constructed by **changing the metric model explicitly**.

In the uncoupled linear case, put

\[
y=\sqrt{J/m}\,b,
\]

so q and y are length-valued coordinates with the same kinetic normalization. Add auxiliary coordinates u and v, also measured in length, and define

\[
d\Sigma^2=dq^2+dy^2+2\,du\,dv-H(q,y)du^2,
\qquad
H=\frac{\Omega_R^2q^2+\Omega_B^2y^2}{c^2}. \tag{R19}
\]

Its determinant is −1. Its u–v block has negative determinant and hence one positive and one negative eigenvalue; the two transverse directions are positive. Thus it is a one-time Lorentzian auxiliary metric, not the previous constant product ansatz.

### 6.2 Geodesic equations

The nonzero transverse connection coefficients are

\[
\Gamma^q_{uu}=\frac{\Omega_R^2q}{c^2},\qquad
\Gamma^y_{uu}=\frac{\Omega_B^2y}{c^2}. \tag{R20}
\]

All Γᵘ_AB vanish, so u is affine. Choosing du/dτ = c gives

\[
\ddot q+\Omega_R^2q=0,\qquad
\ddot y+\Omega_B^2y=0. \tag{R21}
\]

The remaining coordinate v can be chosen to satisfy the null constraint; differentiation of that constraint using (R21) gives its geodesic equation. Explicitly,

\[
\dot v=\frac{\Omega_R^2q^2+\Omega_B^2y^2-\dot q^2-\dot y^2}{2c}. \tag{R22}
\]

These null curves have zero auxiliary proper time. The mechanical parameter τ in (R21) is therefore an affine/evolution parameter, not the proper time induced by dΣ².

### 6.3 Curvature and interpretation

Using Rᵃ_bcd = ∂cΓᵃ_db − ∂dΓᵃ_cb + Γᵃ_ceΓᵉ_db − Γᵃ_deΓᵉ_cb, the notebook finds

\[
R^q{}_{uqu}=\frac{\Omega_R^2}{c^2},\qquad
R^y{}_{uyu}=\frac{\Omega_B^2}{c^2},\qquad
R_{uu}=\frac{\Omega_R^2+\Omega_B^2}{c^2},\qquad
\mathcal R=0. \tag{R23}
\]

The restoring frequencies are encoded in a nonzero tidal-curvature operator even though the Ricci scalar is zero. The metric is not Ricci-flat. Its frequencies were placed in H; the construction is an exact geometric encoding of a chosen oscillator, **not an independent prediction of 1 Hz** and not the original extended vacuum solution.

This metric is an auxiliary configuration-space construction. Its coordinates must not be identified with measured spacetime locations without an additional physical theory. No spacecraft worldline, propulsion law or energy-condition conclusion follows from the lift alone.

## 7. Correct treatment of the original metric and field action

### 7.1 A dimensionally consistent product-metric diagnostic

If one wishes to retain a diagnostic informational product, use dimensionless coordinates a = q/r₀ and b, and length-valued metric scales L_R and L_B:

\[
ds_{ext}^2=ds_{phys}^2+L_R^2da^2+L_B^2db^2. \tag{R24}
\]

For timelike lifted curves this implies

\[
d\tau_{ext}^2=d\tau_{phys}^2
-\frac{L_R^2da^2+L_B^2db^2}{c^2}. \tag{R25}
\]

With constant L_R and L_B, the internal curvature and mixed curvature vanish. The exact product has no additional projected source from that factor; extended vacuum at this order requires G⁽⁴⁾ = 0. It does not source a nonvacuum Alcubierre warp metric. The product (R24) and auxiliary lift (R19) are different constructions and are not combined as though they were the same metric.

Vanishing mechanical stiffness at fixed positive inertia has a regular free-motion limit. Sending L_R to zero instead makes the product metric degenerate; that endpoint is not an ordinary smooth extended metric or a demonstrated recovery of GR.

### 7.2 Local correction to the old vector action

For comparison only, retain the old kinetic sign, repair its spacelike constraint and introduce a dimensionally specified kinetic density coefficient A_R:

\[
\mathcal L_R=\frac{A_R}{2}\nabla_\mu R_\nu\nabla^\mu R^\nu
+\lambda(R^2-r_0^2). \tag{R26}
\]

With length-valued spacetime coordinates and radius, A_R has energy-density units and λ has units J/m⁵. Identifying A_R directly with F_n² would require an additional dimensioned conversion; that identification is not made here. At fixed metric, integration by parts gives

\[
A_R\Box R^\nu-2\lambda R^\nu=0,\qquad R^2=r_0^2. \tag{R27}
\]

This corrects the original relative multiplier sign. It does not resolve the old action's negative-kinetic-energy concerns or turn its fixed norm into a radial oscillator. Equations (R26)–(R27) are **not** part of the adopted effective model and are not claimed to be a healthy gravitational completion. In particular, the vector field has orientation degrees of freedom which cannot be recovered from F(R²) alone.

## 8. Numerical example and quantities that can be reported

As an illustrative normalization, choose

- ℓ_match = r₀ = 1 m;
- m = h/(4π²cℓ_match) = 5.5985503686 × 10⁻⁴⁴ kg;
- J = mr₀²;
- Ω_R = Ω_B = 2π rad/s;
- χ = α = β = 0;
- q(0) = 0.01 m, q̇(0) = 0;
- b(0) = 0, ḃ(0) = 0.005Ω_B.

Then

\[
q(\tau)=0.01\cos(2\pi\tau)\ \mathrm m,\qquad
b(\tau)=0.005\sin(2\pi\tau), \tag{R28}
\]

where the numerical argument uses τ in seconds. The conserved **mechanical** energy is approximately **1.381386934 × 10⁻⁴⁶ J**. This is the energy of the illustrative reduced coordinates, not the energy needed to create a warp bubble. The effective inertia is not the mass of a spacecraft.

Independent DOP853 integration over 0–5 s with rtol = 10⁻¹¹ and atol = 10⁻¹³ agrees with the normalized analytic state to maximum absolute error **2.66 × 10⁻¹²**. The relative mechanical-energy drift is **6.17 × 10⁻¹¹**. A separate stable coupled run verifies conservation after frequency splitting.

No mass density is reported: no physical volume, local matter action or stress tensor has been supplied. The former 1.2 × 10²⁸ kg/m³ estimate and the formulas used to obtain it are withdrawn, not replaced by another unsupported density. Positive mechanical energy is not a proof of WEC or NEC for a gravitational source.

The old matching formulas ℓ = c/(2πr_b), Λ = c/(2πv_s) and Λ ≈ c²/(Ω₀v_s) are not retained. They are replaced by explicitly dimensioned mechanical parameters and coordinate conversions. In particular, no coupling scale is inferred from a rate-squared equated to a squared displacement.

## 9. Replacement conclusion

The corrected framework defines a conservative effective model for radius and velocity-profile descriptors with consistent SI dimensions and an explicit variational principle. The Planck-force identity is exact for F_n = h/(cτ₀²), while the 1-Hz radius frequency is a matching assumption. A new auxiliary Lorentzian metric provides a geometric representation of the uncoupled linear dynamics, with the corresponding frequencies encoded in its tidal curvature. Coupling generally splits the two mode frequencies, and bounded nonlinear motion requires explicit positivity or energy-barrier conditions.

These results do not establish a self-consistent warp-drive spacetime, remove the need for an energy-condition analysis, or prove physical superluminal transport. The constant informational product in the original construction cannot provide the asserted curvature source. A gravitational extension would need an explicit physical action and stress tensor, solutions of all gravitational constraints, and a separate causal and stability analysis. The present construction is a checked effective starting point for that work, not its completion.

## 10. Resolution of the 20 audited discrepancies

“Withdrawn” means the unsupported result is removed. It does not mean the desired physical result has been proved by another route.

| Audit ID | Disposition | Replacement |
|---|---|---|
| D01 | Corrected | R1–R2 consistently use h/(cτ₀²); exact identity retained. |
| D02 | Reclassified assumption | R3 is a chosen target; title and abstract use 1 Hz / 2π rad/s correctly. |
| D03 | Corrected | R4 has positive spacelike norm and a real variable radius. |
| D04 | Replaced model, not algebra-only repair | R19–R23 provide an explicitly new nonflat auxiliary metric; original product remains flat. |
| D05 | Corrected conventions | R7–R8 have energy units; R24–R25 fix metric dimensions and proper-time sign. |
| D06 | Corrected in chosen effective model | R7 and R11–R12 fix the kinetic normalization and mass–length product. |
| D07 | Replaced unsupported degeneracy | R5–R6 specify a restricted descriptor; R14 gives the generic split spectrum. |
| D08 | Corrected locally | R27 has the relative multiplier sign required by R26; old action is not adopted as a healthy theory. |
| D09 | Replaced constraint | Finite potential allows radius motion; no exact fixed norm is used in the effective radial model. |
| D10 | Unsupported source withdrawn | R24 has no flat-internal-factor source; no extended-vacuum warp solution is asserted. |
| D11 | Invalid density/average withdrawn | No oscillatory Ricci scalar or negative mean is assigned to the flat informational factor. |
| D12 | NEC conclusion withdrawn | No NEC violation is inferred from a timelike contraction. A metric-proportional source saturates the null contraction. |
| D13 | Extended WEC proof withdrawn | Positive mechanical energy is not identified with an all-observer spacetime energy condition. |
| D14 | Corrected quantity | R10 distinguishes total energy from instantaneous kinetic energy and arbitrary plot proxies. |
| D15 | Causal claims withdrawn | Neither global no-CTC statements nor physical FTL follow from an auxiliary geodesic representation. |
| D16 | Incorrect analogy removed | No Maxwell SEC-violation claim is used. |
| D17 | Invalid numerical chain replaced | R28 and the numerical section report checked coordinates and energy, not an unsupported density. |
| D18 | Unsupported scale matching removed | Dimensioned free parameters replace the inconsistent differential/rate matching. |
| D19 | Corrected | R9 and R18 include inertia normalization and initial-energy conditions. |
| D20 | Corrected limit | Free mechanics uses zero stiffness; a zero product-metric length is recognized as degenerate. |

## Remaining boundary between mathematics and physics

The replacement does not determine m, J, the profile f or the couplings from microscopic physics. It does not show how an observer-dependent information measure sources a measured spacetime metric. The null lift is a representation of the assumed mechanics, not experimental evidence for an informational dimension. These are outstanding physical-model questions, not residual sign or factor mistakes.
