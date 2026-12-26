# Rival accounts of the claimed warp-bubble resonance

## Main finding

The paper's explicit linear equations predict **1 Hz**, meaning angular frequency **2π rad/s**, for two independent bubble coordinates. A conventional oscillator tuned to the same frequency gives **exactly the same trajectories and driven response** under the shared protocol. A 1 Hz peak alone therefore cannot identify informational geometry.

Conditional alternatives separate under changes in size, independently controlled stiffness, or amplitude. More fundamentally, the constant product metric printed in the paper has no informational curvature and gives free, not harmonic, informational geodesics. These are competing mathematical readings of an incompletely specified theory, not five independently established physical theories.

The simulations below test reduced-coordinate predictions. They do **not** demonstrate a warp drive, solve the coupled Einstein equations, establish faster-than-light transport, or verify elimination of exotic matter.

## 1. Source, phenomenon, and inference boundary

**Primary source:** D. E. Blackwell and I. Beardsley, *Informational Geometry, the 2π-Hz Resonance, and Warp-Drive Dynamics Without Exotic Matter* (April 2026), version DOI [10.5281/zenodo.19864167](https://doi.org/10.5281/zenodo.19864167). This analysis uses that exact 30-page version, not later simulation papers. The downloaded PDF has Zenodo MD5 `5c19cbc616c308dad28d23c8cc48bca1`.

**Phenomenon inferred from the paper:** spontaneous, stable small oscillations of a bubble-radius coordinate and a shift-profile coordinate, both at f₀ = 1 Hz, together with the proposed interpretation that an extended informational geometry removes the need for physically exotic matter. The first is a reduced dynamical prediction; the second requires a field-theoretic source and energy-condition analysis.

The source's numerical example is an evaluation of analytic harmonic solutions (Appendix B, pp. 25–28). It is not an independent numerical discovery of an eigenfrequency. No measured bubble dataset, instrument noise model, or empirical likelihood is supplied. All data delivered here are synthetic.

| Source component | Where | Computational status |
|---|---|---|
| Radius harmonic equation | Eq. (13), p. 11; (B.1), p. 25 | Sufficient to integrate after normalization |
| Shift-coordinate harmonic equation | Eq. (19), p. 14; (B.2), p. 25 | Sufficient to integrate; physical map to shift unspecified |
| Constant informational metric | Eqs. (11), (18); (A.1), p. 22 | Sufficient for a literal product-geodesic null model |
| Radius fixed-norm action | Eq. (23), pp. 16–17 | Incompatible with fluctuations of an informational coordinate defined solely by that norm |
| Quartic correction | (B.8–B.9), p. 28 | Functional form given; coefficient not determined |
| Curvature, projection energy, bulk WEC | Appendix A | Not closed by a nonconstant metric and complete stress tensor |

The rivals below are inferred alternatives, not claims that the paper explicitly endorses every alternative. No outside study is used to assign their parameters. The conventional models are deliberately matched mathematical countermodels to identifiability.

## 2. Common state, observation map, and equations

Use dimensionless perturbations q = (q_R, q_B) and proper time τ in seconds. For the comparison protocol, set coordinate time t = τ. Let

- q_R = (r − R₀)/R₀, so the observed radius is r = R₀(1 + q_R).
- q_B = δ(v_s/c), so the observed shift amplitude is β = β₀ + q_B, β₀ = 0.1.
- If a spatial profile is needed, set Nˣ/c = −β f(r_s), Nʸ = Nᶻ = 0 using the shape in Section 7.

**These observation maps are added closures.** The paper leaves I_B[Nⁱ] unspecified and is inconsistent about dimensional normalizations. It does not uniquely imply these maps. Constant rescaling preserves its linear oscillator equation, so normalizing q_R does not alter that equation's frequency prediction. q_B is an amplitude descriptor, not a prediction of net spacecraft displacement.

The common reduced dynamical family is

$$\ddot q+2\gamma\dot q+Kq+\alpha q^{\circ3}=F(\tau),$$

where q^{∘3} acts component by component. K has units s⁻²; α also has units s⁻² because q is dimensionless. Each model has a unit normalized inertia. F has units s⁻². This is a matched generalized acceleration protocol, not a calibrated force in newtons or input power in watts.

For conservative runs, γ = 0 and F = 0. The normalized energy is

$$E_* =\tfrac12\dot q^T\dot q+\tfrac12q^TKq+\tfrac\alpha4\sum_iq_i^4.$$

It has units s⁻² and is not an energy in joules without an independently specified physical inertia and coordinate scale. There are no spatial boundaries in this zero-dimensional modal experiment.

### P — Universal informational-mode claim

**Specified equation:**

$$K_P=(2\pi/\tau_0)^2\mathbf1_2,\qquad \tau_0=1\ {\rm s},\qquad \alpha=0.$$

This implements Eqs. (13) and (19) faithfully as reduced equations. For the size and conventional-stiffness interventions, its frequency is held fixed. That implements the paper's claim of a common geometric frequency. It is **conditional**: the source does not supply how its curvature changes under those interventions.

No radius–shift cross coupling is present in the printed oscillator equations. A radial kick alone therefore never excites q_B in P. Its claim of a geometric origin is not an additional observable once K is fixed.

### T — Conventional tuned oscillator

**Rival equation:**

$$K_T=\omega_0^2s\mathbf1_2,\qquad s=\frac{k/k_{\rm ref}}{M/M_{\rm ref}},\qquad \omega_0=2\pi\ {\rm s}^{-1},\quad\alpha=0.$$

This is two ordinary elastic generalized coordinates with k_ref/M_ref = ω₀². Their reference frequencies are tuned equal. Radius is not assumed to set stiffness. At s = 1, T and P have identical differential equations, including any shared damping and forcing.

**Exact identifiability result:** uniqueness of the initial-value problem implies q_P(τ) = q_T(τ) for all shared inputs whenever s = 1 and τ₀ = 1 s. No amount of lower measurement noise, longer observation, or denser sampling separates them in this subspace. Free fits of T to each condition can also preserve the degeneracy; the stiffness ratio must be independently constrained.

### C — Size-controlled ordinary mode

**Rival equation:**

$$K_C=\omega_0^2(R_{\rm ref}/R_0)^2\mathbf1_2,\qquad R_{\rm ref}=1\ {\rm m},\qquad\alpha=0.$$

A concrete realization is an effective cavity of length 2R₀, wave speed v_* = 4 m/s, fundamental frequency v_*/(4R₀). Two independent channels with that law reproduce the reference pair. Equivalently, choose fixed modal inertia and k(R₀) ∝ R₀⁻². The speed is calibrated to match 1 Hz at 1 m; it is not c, and this is not a derived prediction of general relativity. At reference size it matches P and T. At fixed v_* its frequency scales as R₀⁻¹.

### G — Literal constant product-metric geodesics

For the literal leading-order metric in (A.1),

$$ds_{\rm ext}^2=g_{\mu\nu}(x)dx^\mu dx^\nu+\ell^2dI_R^2+\Lambda^2dI_B^2,$$

with constant ℓ and Λ, no cross terms and no x-dependence in the informational block,

$$\Gamma^a{}_{BC}=0,\quad R^{\rm info}_{abcd}=0,\quad\ddot q=0.$$

Thus K_G = 0 and α = 0. This is a literal geometry-only null account, not a claim that all possible informational metrics are flat. Under the common release, q_R stays constant and q_B drifts linearly. The drift leaves a small-perturbation regime eventually; it is not a nonlinear prediction of an actual bubble. Adding the paper's potential produces P, but then the oscillator is supplied by the potential rather than the stated constant metric alone.

### D — Nonlinear sensitivity completion

Use the paper's proposed Duffing form, but choose and disclose a coefficient:

$$K_D=\omega_0^2\mathbf1_2,\qquad\alpha=\eta\omega_0^2/A_*^2,\qquad\eta=0.5,\quad A_*=0.1.$$

Its potential is positive and confining. For one coordinate with small amplitude A,

$$f_D(A)\simeq f_0\left[1+\frac{3\eta}{8}(A/A_*)^2\right].$$

Numerical integration, not that expansion, supplies the table. The coefficient is neither measured nor derived. D is a sensitivity scenario for an unspecified nonlinear completion, not a uniquely falsifiable prediction of ODIM-U. At finite amplitude its two channels need not retain equal frequencies. The A = 0.1 and 0.2 cases intentionally probe beyond the small-amplitude approximation.

## 3. Shared simulation protocols

| Protocol | Values held common across models | Intervention |
|---|---|---|
| Free release | q_R(0) = 0.01; q_B(0) = 0; q̇_R(0) = 0; q̇_B(0) = 0.005ω₀; γ = 0; F = 0 | Baseline at R₀ = 1 m, s = 1 |
| Size sweep | Same initial state, clock, observation operator | R₀ = 0.5, 1, 2, 4 m; 32 s each |
| Stiffness sweep | Same initial state; informational frequency and cavity speed held fixed | s = 0.25, 1, 4; 32 s each |
| Amplitude sweep | q_R(0) = A; q̇_B(0) = 0.5Aω₀; remaining initial values zero | A = 0.001, 0.01, 0.05, 0.1, 0.2; P, T and D; 20 s |
| Harmonic drive | Zero initial state; γ = 0.1 s⁻¹; F_R = 0.001 cos(2πf_dτ) s⁻²; F_B = 0 | R₀ = 1 and 2 m; f_d = 0.1–2.5 Hz; P, T, C, G |

All release comparisons use exactly the same normalized state. A size change at fixed fractional displacement is not a fixed absolute displacement or fixed-energy experiment. In the linear models this does not affect frequency; in nonlinear completions that choice must be specified. D uses a fixed fractional-amplitude nonlinear scale by design.

**Integrator:** SciPy DOP853; relative tolerance 10⁻¹⁰, absolute tolerance 10⁻¹²; maximum internal step 0.025 s; output every 0.005 s. Free frequencies use linearly interpolated descending zero crossings, not FFT peak bins. Nonoscillating traces are reported as such, not assigned a 0 Hz harmonic mode.

For linear drive, the exact steady-state gain is

$$H(f_d)=\left|\omega_n^2-(2\pi f_d)^2+2i\gamma(2\pi f_d)\right|^{-1}.$$

The frequency-response grid evaluates this expression. Four selected conditions were independently integrated to 120 s and fitted over 100–120 s with a sine, cosine and intercept. D's nonlinear forced response is not included; no linear transfer function is silently applied to D. A constant-force table row uses the exact linear step solution rather than a separate numerical run.

## 4. Discriminating predictions

All numbers below are synthetic conditional predictions. “None” means no repeated free oscillation of q_R. All baseline parameters are retained unless stated otherwise.

| Condition and observable | P: universal | T: tuned ordinary | C: size mode | G: product geodesic | D: illustrative nonlinear |
|---|---:|---:|---:|---:|---:|
| R₀ = 1 m, A = 0.01: free f_R (Hz) | 1.000000 | 1.000000 | 1.000000 | None | 1.001873 |
| R₀ = 2 m, A = 0.01: free f_R (Hz) | 1.000000 | 1.000000 | 0.500000 | None | 1.001873 |
| Stiffness/inertia ratio s = 4: free f_R (Hz) | 1.000000 | 2.000000 | 1.000000 | None | 1.001873 |
| A = 0.1: free f_R (Hz) | 1.000000 | 1.000000 | 1.000000 | None | 1.170781 |
| R₀ = 2 m, 1 Hz drive: steady q_R amplitude | 7.95775×10⁻⁴ | 7.95775×10⁻⁴ | 3.37434×10⁻⁵ | 2.53175×10⁻⁵ | Not simulated |
| Radial step F_R = 0.001 s⁻² from rest, τ = 0.25 s: q_R | 2.53303×10⁻⁵ | 2.53303×10⁻⁵ | 2.53303×10⁻⁵ | 3.12500×10⁻⁵ | Not simulated |

The machine-readable companion adds explicit units, conditions and interpretation for seven tests, including the units-reference control and the constrained model N discussed below.

**Largest clean separation in this protocol:** doubling R₀ gives a 0.5 Hz P–C difference, with a driven-amplitude contrast of about 23.6 at a 1 Hz drive. The stiffness intervention gives a 1 Hz P–T difference at s = 4 **only if** ordinary stiffness can be independently changed without also changing the proposed informational curvature. The paper does not establish such selective control.

**Amplitude discrimination:** raising A from 0.01 to 0.1 changes D's simulated f_R from 1.001873 to 1.170781 Hz. It does not distinguish a nonlinear informational geometry from an ordinary nonlinear oscillator: both can have the same quartic potential.

**Precision conditions:** two frequency predictions separated by Δf have nonoverlapping symmetric ±ε error intervals when ε < Δf/2. Thus the radius test needs ε < 0.25 Hz per estimate; the baseline P–D contrast needs ε < 0.000936 Hz. These are separation criteria, not noise-derived confidence limits. A 32 s record has a raw Fourier bin width 0.03125 Hz; sub-bin estimation requires adequate signal-to-noise and a justified waveform model. Numerical integration errors here are much smaller than any of these proposed differences.

**Clock control:** changing a numerical time unit must leave physical predictions unchanged. If τ₀ denotes a physical invariant, it remains 1 s = 1000 ms, not “one of whichever unit is selected.” Physically varying τ₀ would change P's f = 1/τ₀, but no method for varying that alleged invariant is supplied. This is a dimensional-consistency check, not a proposed laboratory manipulation.

## 5. A rival already inside the paper: exact norm versus radius oscillation

The action (23) imposes R_μR^μ = −ℓ₀², and the informational radius is I_R = F(R_μR^μ). Taken exactly,

$$\frac{d I_R}{d\tau}=F'(R^2)\frac{d(R^2)}{d\tau}=0.$$

Accordingly, the **fixed-norm radial model N** has q_R(τ) = 0 after choosing its equilibrium norm, even under an applied radial generalized force; the Lagrange multiplier supplies the reaction. A consistent projected realization is q_R = q̇_R = 0 with multiplier λ_R = F_R, and the remaining shift coordinate may independently obey the stated harmonic equation. This is a constrained differential-algebraic model.

It cannot share a nonzero initial radial displacement with P: that state is inadmissible. It is therefore not included in a misleading “matched release.” The shared admissible comparison is a radial step from rest, for which N predicts zero radial response while P predicts 2.53303×10⁻⁵ at 0.25 s. Orientation modes of R can still exist; a mode defined solely by its norm cannot. Reversing the sign of the constraint to repair the paper's spacelike convention does not remove the fixed-norm obstruction.

This is an algebraic test, not an additional integrated trace. To retain a breathing radius, replace the exact norm constraint by a finite restoring potential or introduce a separate variable not defined only by that fixed norm.

## 6. Why the source does not yet specify a unique curvature model

These source-specific inconsistencies limit inference; they are not parameters silently repaired by the simulation.

1. **Constant metric versus curvature restoration.** Equations (11), (18) and (A.1) use constant informational components. The intrinsic informational curvature is zero, and product slices at fixed I have zero extrinsic curvature. Oscillating a coordinate along a path does not make this fixed flat block curved. Equation (A.7)'s nonzero curvature therefore needs additional metric dependence or cross terms. The geodesic-deviation operator Rᵃ{}_{bcd}uᵇuᵈ, not an uncontracted curvature tensor alone, controls relative-trajectory oscillations. No such specified operator derives the numerical 1 Hz eigenvalue here.
2. **The frequency is matched, not independently computed.** Section 4.5 explicitly says “setting ω₀ = 2π rad/s.” The reduced simulations reproduce that assigned value. A potential with k/M = ω₀² has that frequency whether its interpretation is informational or elastic.
3. **Dimensional mismatch prevents a calibrated energy simulation.** The abstract states F_n = hc/τ₀², whereas the displayed Eq. (1), checked in the page image, is F_n = h/(cτ₀²), consistent with its numerical force 2.210219×10⁻⁴² N. Using the latter, the Planck-force identity is an algebraic cancellation to h/ℏ = 2π and does not independently pick a macroscopic time scale. The displayed bridge hc/(4π²) has units J·m, not kg·m. A dimensionally consistent ordinary oscillator with k = F_n/ℓ and mass M would instead give ℓM = h/(4π²c) = 5.59855×10⁻⁴⁴ kg·m at the stated frequency. This is an alternative repair, not the paper's formula. Also, its ω₀² = k/(ℓm_eff) with that k has units m⁻¹s⁻² if m_eff is a mass. The proper-time additions likewise need explicit coordinate dimensions and conversion factors. Consequently the supplied ℓ and Λ values are not used to claim SI energies.
4. **Sign convention.** The paper calls R spacelike while using R² < 0 with signature (−,+,+,+). Under that signature a spacelike vector has positive squared norm. The reduced simulation does not require choosing a vector-signature repair.

A curvature-based completion could be constructed in many ways. Its metric, clocks and projection map would need to be fixed before it yields distinct predictions beyond the phenomenological oscillator equations.

## 7. Separate test of the exotic-matter claim

### 7.1 Precise 4D GR metric account

For the stated Alcubierre-type geometry, use x⁰ = ct, unit lapse, spatial metric δᵢⱼ, shift βˣ = −β f(r), and

$$f(r)=\frac{\tanh[\sigma(r+R_0)]-\tanh[\sigma(r-R_0)]}{2\tanh(\sigma R_0)},\qquad\sigma=10/R_0.$$

Define the required source by T_μν = c⁴G_μν/(8πG). The ADM Hamiltonian constraint gives the Eulerian energy density

$$\epsilon=T_{\mu\nu}n^\mu n^\nu
=-\frac{c^4\beta^2}{32\pi G}\left[(\partial_y f)^2+(\partial_z f)^2\right]
=-\frac{c^4\beta^2}{32\pi G}f'(r)^2\sin^2\theta.$$

Here θ is the polar angle from the motion axis. To see the sign directly, for flat spatial slices the constraint is 16πGε/c⁴ = K² − KᵢⱼKⁱʲ. With this shift, the difference is −β²[(∂_y f)²+(∂_z f)²]/2. One negative energy density for a timelike Eulerian observer is sufficient to disprove WEC for the required 4D source.

Integrating over a flat slice gives

$$E_{\rm slice}=-\frac{c^4\beta^2}{12G}\int_0^\infty r^2 f'(r)^2dr.$$

This is the integrated Eulerian source energy, **not** a propulsion-energy expenditure or a claim about invariant total ADM mass. The source may require additional stresses, and specifying a metric does not specify an available material that can produce it.

Using c = 299792458 m/s and G = 6.67430×10⁻¹¹ SI:

| R₀ (m) | Wall thickness 1/σ (m) | β | E_slice (J) | Equatorial wall ε (J/m³) |
|---:|---:|---:|---:|---:|
| 1 | 0.1 | 0 | 0 | 0 |
| 1 | 0.1 | 0.01 | −3.37266×10³⁹ | −3.00965×10³⁹ |
| 1 | 0.1 | 0.1 | −3.37266×10⁴¹ | −3.00965×10⁴¹ |
| 2 | 0.2 | 0.1 | −6.74532×10⁴¹ | −7.52412×10⁴⁰ |

This computation uses the paper's metric as input, not a dynamically produced solution. The normalized coordinate traces are not fed back into Einstein evolution. A 1 Hz oscillation, if imposed on β or R₀, does not change the negative sign for a nonzero shift with transverse gradients on an instantaneously flat slice.

### 7.2 Literal product-extension account and the discriminant

For constant γ_ab = diag(ℓ²,Λ²), no cross terms and no informational dependence of g_μν, the internal Ricci scalar and slice extrinsic curvature vanish. Thus the mixed projection contributions invoked in (A.4–A.5) vanish. Extended vacuum requires G^(4D)_μν = 0 in the spacetime block. A shaped warp metric with the nonzero source above therefore cannot be a vacuum solution of that **literal product ansatz**.

This is not a no-go theorem for every nonproduct higher-dimensional completion. With nonconstant metrics, cross terms or embedding data, induced 4D stresses can differ. Those functions and their field equations must be supplied before their predictions can be simulated and compared under matched geometry.

Appendix A's positive oscillator-energy expression is not a tensor-level WEC proof. WEC must hold for every timelike vector. Under the decomposition asserted in (A.10), an extended vector (u,0) remains timelike in a block metric, and a negative T^(4D)_μνu^μu^ν cannot be repaired for that vector by a term quadratic in informational velocity. Alternatively, if the projected effective tensor is not the bulk tensor's spacetime block, (A.10) cannot be used as their simple sum. Bulk vacuum T_AB = 0 and projected effective sources must not be conflated.

Likewise, WEC violation alone does not prove NEC violation; pressures and null contractions are needed. The sign of a squared amplitude plotted as a proxy in Appendix B is insufficient for either full tensor test. Our GR calculation establishes only the stated 4D WEC violation, not the full bulk NEC/WEC status.

**Actual discriminating condition:** exhibit a specified extended solution that reproduces the same 4D warp geometry, satisfies its constraint equations, and has acceptable bulk stress contractions for all required directions. The current constant-product construction fails before a resonance experiment becomes relevant. The source does not give enough information for a numerical prediction from a different extended completion, so none is invented here.

## 8. Numerical verification and reproducibility

- **Exact harmonic check:** maximum |q_R,numerical − 0.01 cos(2πτ)| = 2.95×10⁻¹⁴ over 20 s.
- **Observational equivalence check:** maximum P–T state difference at baseline = 0 to machine evaluation.
- **Independent solver refinement:** halve internal maximum step and output spacing, tighten tolerances to 2×10⁻¹²/2×10⁻¹⁴. Maximum state changes are 1.87×10⁻¹³ (P) and 2.00×10⁻¹³ (D at baseline). D's zero-crossing frequency changes by 1.42×10⁻⁹ Hz.
- **Conservative energy check:** largest relative energy drift over all tested P/T/D amplitudes = 1.93×10⁻⁹.
- **Drive check:** maximum relative difference between integrated late-time response and exact linear gain = 1.96×10⁻⁵; the remaining finite-time transient is not a physical model difference.
- **GR quadrature check:** Simpson integration with 10,001 versus 20,001 radial samples over 0 ≤ r ≤ R₀ + 20/σ changes nonzero integrated energies by at most 2.22×10⁻¹⁶ relatively. The omitted tanh-wall tail is exponentially suppressed; the comparison tests quadrature, not uncertainty in the metric ansatz.

The simulation archive contains `simulate.py`, `requirements.txt`, `README.md`, all raw tabulations, the validation JSON and this comparison's figure/table. Run:

```bash
python simulate.py --output results
```

No downloads, random numbers, proprietary data or fitting step are required. Package versions from the run are recorded in `results/validation.json`; the script raises assertions if its numerical verification gates fail. Its parameters are named explicitly in the source; the only command-line argument is the output directory.

## 9. What can and cannot be concluded

The paper's linear equations are computable. Their 1 Hz solutions are not an independent derivation of their physical origin. A radius/stiffness intervention can reject particular fixed-parameter accounts, but a tuned conventional oscillator remains exactly equivalent wherever it is allowed the same K, damping and readout. Amplitude dependence diagnoses a nonlinear restoring law, not whether it is informational.

The most useful immediate theoretical deliverable would be one dimensionally consistent, nonconstant extended metric and action that allow a varying radius, derive the mode spectrum, and determine the projection stresses. Until then, the discriminating table is a conditional test plan for explicit reduced accounts—not empirical evidence for a working warp bubble or for exotic-matter elimination.
