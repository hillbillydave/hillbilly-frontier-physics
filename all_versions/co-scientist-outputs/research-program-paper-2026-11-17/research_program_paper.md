# Observer-Dependent Information Geometry: Mathematical Repairs, Reproducible Computation, and Preparation for Predictive Testing

**David E. Blackwell**  
Hillbilly Storm Chasers Research Division  
ORCID: 0009-0001-8447-9113

**Full working manuscript · 17 November 2026 · Version 1.0**

*Draft attribution for author review. Material originating in the collaborative work of Blackwell and Ian Beardsley is credited throughout; final authorship and contributor agreement remain pending. This manuscript reports a research checkpoint, not an established unified physical theory or a completed confirmatory experiment.*

## Abstract

Observer-dependent measurement can change an inferred geometry without changing physical spacetime. We reconstruct the ODIM, ODIM-U, Quiet Scalar Time Framework (QSTF), Foundry and associated application program around that distinction. Drawing on a version-resolved register of 29 publication records, targeted mathematical audits and executable repair packages, we separate verified relations from constitutive assumptions, unresolved physical identifications and failed derivations. The surviving core consists of declared measurement channels, likelihood information or explicitly chosen feature metrics, and operationally defined residual statistics. We retain the complete rate-coordinate chain rule, correct the radial variations of Frontier II, and replace an inconsistent radial stencil with a conservative discretization possessing a fixed-source discrete energy-dissipation identity. A minimal scalar action is presented only as a replacement effective model; the full original nonminimal action remains unvaried. The observational contribution is an isolated QSTF workflow with 76 passing regression tests. It processes 136 existing residual exports and reproduces 728 prior sensitivity ratios with maximum relative discrepancy of 1.87 × 10⁻¹⁴. Repeated generated exports and reports are byte-identical apart from intentionally varying manifest timestamps. We also reserve 13 external archival PPTA-DR3 sources using repository metadata and conservative local-overlap exclusions. Exact SHA-256 hashes of 26 input files were computed by opaque byte transfer without interpreting measurement values. Investigator exposure declarations remain outstanding, so the cohort is not certified untouched. Collider, galaxy, material and engineering examples are retained within their demonstrated mathematical or computational scope. No held-out predictive advantage, source-normalized gravitational derivation, superconducting material or propulsion result is established. The outcome is a reproducible research specification with an explicit boundary between completed repairs and the next scientific test.

**Keywords:** information geometry; measurement channels; pulsar timing; reproducibility; gradient flow; effective field models; outcome-access history.

## 1. Introduction

A measurement is made through an instrument, a processing pipeline and a model. Each can affect the distinctions retained in the recorded data. A geometric description constructed from those records can therefore depend on observational access. The physical significance of that dependence is a separate question. A change in a feature-space distance does not, by itself, imply a change in a clock rate, gravitational field or material state.

The research program considered here explored this question through ODIM and ODIM-U, QSTF, the Foundry capacity–expansion framework, radial field models and several application studies [W01–W29]. The papers share terminology and mathematical motifs. They do not yet supply one independently validated mechanism connecting pulsar residuals to gravity, collider cross sections, material response or proposed devices. Treating the shared language as such a mechanism would conceal the assumptions that a test must examine.

The present work consolidates the repairs and new computational work documented at the 17 November 2026 checkpoint. It carries forward earlier targeted audits, incorporates the v1.1 mathematical supplement, and adds the frozen QSTF supported-format workflow and an external-cohort reservation. Earlier results are identified as carried-forward evidence rather than presented as new experiments performed during manuscript preparation. The underlying publications and historical prototypes are preserved.

The contribution is methodological. We make the definitions internally consistent where possible, provide counterexamples where necessary, and record which physical claims remain untested. The mathematical repairs are useful even if the larger physical interpretation ultimately fails. Conversely, a successful unit test cannot substitute for a discriminating observation.

In this paper, we first define the evidentiary categories and the measurement-first mathematical core. We then examine the residual statistic, lapse assumptions and radial dynamics. We report the QSTF software results and the cohort-selection record before reviewing the remaining application modules. The discussion identifies what would constitute a genuinely new scientific result beyond this checkpoint.

## 2. Materials, scope and evidentiary classification

### 2.1. Source corpus and version control

The source register contains 29 Academia publication records, including duplicates and distinct versions. Several long works received targeted rather than page-complete review. The register preserves titles, selected versions, file hashes and recorded coverage. It does not certify every bibliography entry or priority claim. In particular, the original Frontier paper is identified by its version DOI, 10.5281/zenodo.19531294, rather than by a concept DOI that now resolves to a later installment.

The synthesis uses four kinds of evidence: explicit algebraic or geometric calculations; executable numerical checks; reproduction of existing exploratory artifacts; and repository/access metadata. These kinds of evidence answer different questions. The new cohort's hash ledger, for example, checks input identity and records access. It says nothing about forecast skill.

### 2.2. Equation and claim status

We assign **A** to a relation verified within its stated mathematical or computational domain; **B** to an explicit model assumption; **C** to an unresolved derivation or untested physical identification; and **D** to a specified claim contradicted by algebra, a counterexample or the implementation actually used. A result can be A conditional on B assumptions. The label A never means that the assumptions are established laws of nature.

| Construction or claim | Status at this checkpoint |
|---|---|
| Likelihood information and metric pullback under stated regularity/rank conditions | A |
| Selected feature weights, residual kernel, boost, floor and gap policy | B |
| Raw Hessian transforms as a metric under arbitrary nonlinear reparameterization | D |
| Residual-weighted duration is measured physical proper time | C |
| QSTF ratio, duration and span are three independent coordinates | D |
| Complete nonzero-rate coordinate chain rule | A |
| Capacity ratio specifies a physical lapse | B as a postulate; C as a derivation |
| Corrected Frontier II Euler–Lagrange equations | A |
| Unconstrained minimum-energy stability of the written Frontier II gradient block | D |
| Conservative radial replacement and fixed-source energy identity | A within the stated discrete model |
| Geometry independently predicts the imposed resonance frequency | C |
| Corrected material-response arithmetic | A within a B response map |
| Demonstrated room-temperature superconductivity or propulsion | C; not demonstrated |
| QSTF supported-format reproduction | A within its tested input contract |
| Reserved cohort is certified untouched | C; investigator history remains unknown |

The distinction between C and D matters. A missing experiment is not a failed experiment. A wrong derivative, however, is not merely an open interpretation.

## 3. A measurement-first mathematical core

### 3.1. Measurement channel and information

Let z be a model variable, y a recorded outcome and θ a parameter vector. A specified observation channel K_O gives

$$
p_O(y\mid\theta)=\int K_O(y\mid z)p(z\mid\theta)\,dz.
$$

(1)

When differentiation and integration are justified, the score defines

$$
\mathsf I^{(O)}_{ab}(\theta)
=\mathbb E_{p_O}[\partial_a\log p_O\,\partial_b\log p_O].
$$

(2)

This matrix is positive semidefinite because its quadratic form is the expectation of a square. It is positive definite only in identifiable directions. For a parameter-independent channel, the observed score is the conditional expectation of the original score. Conditional variance then gives information contraction, consistent with the data-processing treatment of Fisher information [R1]. This is an operational meaning of observer dependence; it is not a spacetime field equation.

For a Bernoulli parameter 0 < θ < 1 observed through an independent binary-flip channel of probability 0 ≤ e ≤ 1/2,

$$
p_O=e+(1-2e)\theta,\qquad
\mathsf I_O=\frac{(1-2e)^2}{p_O(1-p_O)}.
$$

(3)

At e = 1/2, the recorded distribution is independent of θ and the information vanishes. An invertible observer-to-observer coordinate map cannot recover information removed by such a channel.

### 3.2. Relative entropy, pullbacks and signature

For finite-dimensional states with supp(ρ) contained in supp(σ), define

$$
D(\rho\Vert\sigma)
=\operatorname{Tr}[\rho(\log\rho-\log\sigma)].
$$

(4)

Under a common completely positive trace-preserving map, relative entropy is non-increasing [R2]. This corrects the opposite unrestricted direction in earlier formulations. It does not establish the sign of a time derivative when both the state and reference evolve. A changing reference contributes to that derivative and must be included in a dynamical model. Relative entropy is dimensionless in a fixed logarithmic convention; comparing it with bits per unit volume requires an explicit volume and conversion convention. No universal numerical information-density limit is established here.

For a feature map F and a declared ambient metric or weight W, the pullback is

$$
G=J_F^{T}WJ_F.
$$

(5)

It is essential to distinguish a likelihood-derived information matrix from an analyst-selected positive weight. Either can be useful, but only the former has the stated statistical origin. A positive-definite W produces a positive-definite pullback only when the feature Jacobian has full column rank.

A scalar Hessian does not obey this transformation rule in an arbitrary chart. In one dimension,

$$
\frac{d^2D}{du^2}
=D_{\xi\xi}(\xi')^2+D_\xi\xi''.
$$

(6)

The additional term disappears at an appropriate stationary point or under a specified restriction; monotonicity of ξ alone does not remove it. Likewise, a real invertible coordinate change cannot turn a positive-definite information metric into a Lorentzian metric. Any physical spacetime structure therefore requires additional assumptions.

Metric compatibility supplies a further restriction: if a proposed wave operator is built from the Levi-Civita derivative of the same metric, ∇g = 0 makes its covariant wave operator on g identically zero. A nontrivial metric-evolution proposal must specify a different operator or additional structure rather than infer dynamics from that tautology.

### 3.3. An optional geometric statistic is not an observed residual

A local information norm can be written as

$$
d_O^2=\Delta\theta^T\mathsf I_O\Delta\theta.
$$

(7)

For small displacements this is a tangent-space approximation, not a general exact finite geodesic distance. Its natural statistical units are dimensionless. A duration-valued alternative statistic therefore requires a scale, for example

$$
S_{\mathrm{geo}}=t_*\psi(d_O),\qquad t_*>0.
$$

(8)

The scale, function and reference estimator are additional choices. A Gaussian example with known residual variance gives information 1/σ_r² for its mean and a standardized mean contrast |Δμ|/σ_r. An observed timing residual is not automatically that contrast. We do not identify S_geo with the measured-residual statistic below or recompute an existing catalog using that identification.

## 4. QSTF as an operational residual statistic

### 4.1. Definition and numerical estimand

For a declared timing solution, let R_i be residuals and t_i epochs in seconds. The implemented descriptive smoother uses equal row weights and a centered time-distance Hann taper:

$$
S_i=\frac{\sum_j w_{ij}|R_j|}{\sum_j w_{ij}},\qquad
w_{ij}=\frac12\left[1+\cos\left(\frac{\pi(t_j-t_i)}{h}\right)\right]
$$

for |t_j − t_i| ≤ h, and w_ij = 0 otherwise.

(9)

This taper is largest at the center. It replaces the center-suppressing sign in the printed QSTF kernel [W12]. Partial windows are renormalized, and separate rows at different frequencies are not silently pooled into independent epochs.

With a disclosed floor ε > 0, set S_* = max(S, ε) and define

$$
B(S_*)=1+\frac{a}{1+\exp[(S_*-S_q)/w]},\qquad
f_Q=\frac{S_{\mathrm{ref}}}{S_*}B(S_*),
$$

(10)

$$
T_Q=\int_{\mathcal I}f_Q(t)\,dt,\qquad
R_Q=\frac{T_Q}{s},\qquad s=t_{\mathrm{end}}-t_{\mathrm{start}}>0.
$$

(11)

Here a ≥ 0 is dimensionless; S_ref > 0, S_q ≥ 0, w > 0 and ε > 0 have residual-time units, and the kernel halfwidth satisfies h > 0. T_Q has duration units and R_Q is dimensionless. Numerical integration is trapezoidal integration of the sampled weights, not an assertion that the unknown continuous residual signal has been reconstructed exactly.

The unamplified case is a = 0, corresponding to the earlier BOOST_FACTOR = 1. It still contains inverse-residual weighting. Above the floor, f_Q decreases with residual magnitude; below the floor it is constant. Large values can therefore arise from the definition and regularization without establishing a physical slowing of a clock. Changing S_ref alone rescales T_Q and R_Q.

The reproduction configuration fixes S_ref = S_q = 10⁻⁶ s, w = 2 × 10⁻⁷ s and a 90-day gap diagnostic. Six settings combine h = 30, 90 or 180 days with a = 0 or 9 and ε = 10⁻¹² s. Two additional settings use h = 90 days, a = 0 and ε = 10⁻⁹ or 10⁻⁸ s. The baseline setting is h = 90 days, a = 0, ε = 10⁻¹² s. These are historical reproduction choices, not preregistered scientific optima.

The main full-span statistic retains trapezoidal contributions across the supplied times. Separate diagnostics exclude intervals longer than the declared gap limit and report both supported-duration and full-span denominators. Exact duplicate times must have smoothed S values agreeing at relative tolerance 10⁻¹²; conflicting values cause failure instead of an arbitrary overwrite.

### 4.2. Dependent coordinates and geometric interpretation

The identity T_Q = R_Q s means that the three plotted quantities contain only two independent coordinates. With u = s/s_* for a fixed reference span, a dimensionless embedding is X(R_Q,u) = (R_Q,R_Q u,u). Its Euclidean induced metric and Gaussian curvature are

$$
(G_Q)_{11}=1+u^2,\quad (G_Q)_{12}=(G_Q)_{21}=R_Q u,\quad (G_Q)_{22}=1+R_Q^2.
$$

$$
K_Q=-\frac{1}{(1+R_Q^2+u^2)^2}.
$$

(12)

A curved two-dimensional surface can thus occupy a flat three-axis plotting space. This calculation does not identify three physical times. Axis normalization affects the induced geometry. A metric determinant or a Hessian of point density is not substituted for a Riemann curvature tensor.

### 4.3. The complete rate-coordinate identity

For a smooth branch with a_φ(φ) = dφ/dλ nonzero,

$$
\lambda-\lambda_0=\int_{\phi_0}^{\phi}\frac{d\varphi}{a_\phi(\varphi)},
\qquad
\partial_\lambda=a_\phi\partial_\phi,
$$

(13)

$$
\partial_\lambda^2D
=a_\phi^2D_{\phi\phi}+a_\phi a_\phi'D_\phi.
$$

(14)

The drift term is retained. Zeros of the rate, resets and discontinuities require separate matching or branch treatment. Neither λ nor T_Q becomes physical proper time by this identity. In the earlier dimensionless substitution E = a_φ and Π = D_φφ, dropping the drift under an admissible restriction gives −E²Π, not −Π/E. The latter expression therefore does not follow from this coordinate argument.

## 5. Conditional spacetime and scalar sectors

### 5.1. A lapse postulate is not a gravitational derivation

Use signature (−,+,+,+). In an ADM decomposition [R3],

$$
ds^2=-N^2c^2dt^2+h_{ij}(dx^i+\beta^i dt)(dx^j+\beta^j dt).
$$

(15)

For coordinate velocity v^i,

$$
\left(\frac{d\tau_{\mathrm{phys}}}{dt}\right)^2
=N^2-\frac{h_{ij}(v^i+\beta^i)(v^j+\beta^j)}{c^2}.
$$

(16)

The Foundry identification N² = Π/E [W07,W15,W20] can be retained as a constitutive postulate for positive quantities with matched units. It is not obtained from Eq. (14). For stationary zero-shift observers it gives dτ_phys/dt = √(Π/E), not Π/E. The component relation g_00 = −Π/E additionally uses the length-valued temporal coordinate x⁰ = ct and zero shift.

A lapse prescription leaves the spatial geometry, shift and source equations undetermined. A vanishing coordinate component does not establish a horizon. If N depends on a field being varied, its field dependence contributes to the variation. These restrictions prevent a prescribed metric from being presented as an emergent prediction.

### 5.2. A limited replacement scalar model

In units c = ℏ = 1, a candidate effective sector is

$$
S_{\mathrm{eff}}=\int d^4x\sqrt{-g}
\left[\frac{M_{\mathrm{Pl}}^2}{2}\mathcal R
-\frac12 Z(\phi)(\nabla\phi)^2-V(\phi)\right]+S_m,
\qquad Z(\phi)>0.
$$

(17)

The scalar equation and stress tensor are

$$
Z\Box\phi+\frac12 Z'(\nabla\phi)^2-V'=0,
$$

(18)

$$
T^{\phi}_{\mu\nu}
=Z\partial_\mu\phi\partial_\nu\phi
-g_{\mu\nu}\left[\frac12 Z(\nabla\phi)^2+V\right].
$$

(19)

For dimensionless φ, Z has mass-squared units and V mass-to-the-fourth units. A constant solution requires V′(φ₀) = 0. Removing the scalar contribution to the cosmological term also requires V(φ₀) = 0 and vanishing gradients. The remaining GR solution need not be flat.

Equations (17)–(19) are a deliberately limited replacement. They are not the joint variation of the original ODIM-U action [W09,W10]. That original includes nonminimal terms such as βφℛ and γ(∇_μφ∇_νφ)ℛ^μν, along with metric/information contractions whose dependencies require specification. If φ is constrained to D(ρ∥σ), variations of the states and reference cannot be omitted by treating φ as an unrelated independent field. Metric-dependent references, boundary terms and coupled stress conservation remain open. No ghost-freedom claim for the original action follows from the replacement's kinetic sign.

A source-normalized weak-field result would have to establish the field equations and mass normalization independently. In particular, reproducing an exterior coefficient after inserting 1 − 2GM/(rc²) into a ratio and imposing the Schwarzschild spatial metric is a consistency calculation, not a derivation of that coefficient [W29].

## 6. Radial models: exact variation and conservative replacement

### 6.1. Frontier II

The written radial functional is

$$
\mathcal S_{\mathrm{II}}=4\pi\int r^2
\left[\frac12(\Pi')^2-\frac12(E')^2+\frac12(M')^2
-V+\gamma(f')^2\right]dr,\qquad f=\Pi/E.
$$

(20)

Here M is the third field of Part II, not an independently normalized gravitating mass. For constant γ, E ≠ 0 and compatible boundary variations, let Q = (r² f′)′. The accepted variations are

$$
(r^2\Pi')'+r^2V_\Pi+\frac{2\gamma}{E}Q=0,
$$

(21)

$$
-(r^2E')'+r^2V_E-\frac{2\gamma\Pi}{E^2}Q=0,
\qquad (r^2M')'+r^2V_M=0.
$$

(22)

These supersede the equations printed for that functional [W25]. At Π = E = 1, its Π/E gradient matrix has determinant −1 for every γ. The unrestricted gradient form is indefinite, so an unconstrained minimum-energy stability claim is withdrawn. Stationary saddles are not excluded by that observation; their existence and stability would require a specified admissible space and further analysis.

The entropy proxy is also narrowed. A single term p log(p/q) is not a normalized binary relative entropy and need not be nonnegative. Replacing it with a Bernoulli divergence after explicitly normalizing both probabilities changes the model and must be identified as a replacement.

### 6.2. Frontier III and the actual terminal fields

The distinct quadratic energy used in Part III [W26] is

$$
\mathcal E=\int_0^R r^2\left[
\frac\lambda2(f-1)^2+\frac\beta2(f-O)^2
+\frac{\kappa_f}{2}(f')^2+\frac{\kappa_E}{2}(E')^2
+\frac\eta2(E-1)^2\right]dr.
$$

(23)

With O fixed, λ, η, κ_f and κ_E positive, and β nonnegative, weighted gradient flow in the inner product ∫r²uv dr gives

$$
f_t=-\lambda(f-1)-\beta(f-O)+\kappa_f\Delta_r f,
\qquad
E_t=-\eta(E-1)+\kappa_E\Delta_r E,
$$

(24)

where Δ_r u = r⁻²(r²u′)′. The E equation is decoupled in this selected model. The term involving O is prescribed forcing, not a derived dynamical observer.

The printed Part III stencil gives 10 + 2h²/r² for u = r² instead of the analytic value 6. The appendix uses a different, double-centered composition and gives 6 + 2h²/r² in the smooth interior. Its additional checkerboard and boundary-adjoint issues motivate a replacement rather than a claim that the printed and implemented operators coincide.

The appendix reconstruction reproduces the rounded published coefficient pairs, but the corresponding logs are not the terminal fields. Table 1 gives fits recomputed from the actual terminal appendix states over 10 ≤ r ≤ 25. Times are model times, not calibrated physical seconds.

**Table 1. Legacy appendix terminal diagnostics, not conservative-replacement outputs.**

| Source profile | Terminal model time | C₀ | C₁ |
|---|---:|---:|---:|
| Gaussian | 5.001 | 0.997880701 | 0.045643093 |
| Power law | 5.001 | 0.999844507 | 0.004290012 |
| Exponential | 5.001 | 0.997895225 | 0.069487607 |
| Flat | 1.501 | 0.999760435 | 0.004931172 |

The coefficients describe a finite-window C₀ + C₁/r fit. They are not universal asymptotic charges. In an unforced exterior, the homogeneous linear response instead has a screened exp(−μr)/r form with μ² = (λ + β)/κ_f when that ratio is positive. Particular solutions depend on the source.

### 6.3. Shell-volume discretization and energy law

For cell faces r_i, define positive shell weights m_i = (r_{i+1}³ − r_i³)/3. Shared face fluxes, zero flux at the origin and a declared outer Dirichlet condition give a symmetric stiffness matrix K. With diagonal mass matrix M and H = κ_f K + (λ + β)M, the fixed-source update is

$$
(M+\Delta t H)f^{n+1}=Mf^n+\Delta t b.
$$

(25)

For E_h(f) = ½fᵀHf − bᵀf + constant and d = f^{n+1} − f^n,

$$
E_h(f^{n+1})-E_h(f^n)
=-\frac{d^TMd}{\Delta t}-\frac12d^THd\le0.
$$

(26)

This is a fixed-source discrete identity under the specified positivity conditions. The operator reproduces Δ_r(r²) = 6 on non-outer cells, including the origin cell. Backward Euler remains first order in time, so dissipation does not remove the need for convergence tests. Its trajectories are not represented as bitwise reproductions of the legacy appendix.

### 6.4. Why a four-dimensional host does not close the bridge

A consistent fixed-background Lorentzian host for the two-field radial energy can be defined with kinetic terms −κ_f(∇f)²/2 and −κ_E(∇E)²/2 and the potential in Eq. (23). In declared model units, its static reduction for ds² = −N²dt² + A²dr² + r²dΩ² is

$$
S_{r,\mathrm{static}}=-4\pi\int dt\int dr\,NAr^2
\left[\frac{\kappa_f}{2A^2}(f')^2
+\frac{\kappa_E}{2A^2}(E')^2+V_r\right].
$$

(27)

It becomes −4π∫dt E only for the matching flat-background specialization N = A = 1 and normalization. General spherical symmetry is insufficient. A field-dependent lapse changes the variations. Lorentzian variation also gives second-order dynamics, not the assumed first-order dissipative flow.

For the latter flow, fixed O and vanishing boundary work give dE/dt = −∫r²(f_t² + E_t²)dr. If O changes with time, the balance includes

$$
\left.\frac{d\mathcal E}{dt}\right|_{O}
=-\beta\int r^2(f-O)\partial_t O\,dr.
$$

(28)

This work term has no fixed sign. A calibrated observer-source map and the source's own dynamics are therefore still needed for a closed coupled interpretation.

## 7. QSTF software verification and exploratory reproduction

### 7.1. Supported scope

The new workflow is an isolated replacement for three known workspace prototypes. One shared numerical module is imported by both real-input analysis and synthetic tests. The reader recognizes the four documented narrowband averaged/full residual schemas, including presence or absence of a provided-white residual column. Header identity and units are validated before computation.

The pipeline validates finite values and parameter ranges using explicit exceptions. It rejects incompatible duplicates, unknown configuration keys and equivalent duplicate settings. Error tests include optimized Python, where assertions would be removed. Imports do not start analysis or write research outputs. Output generation is staged, existing destinations are not overwritten, and manifests identify input/configuration/source hashes with generated-file hashes.

Wideband FORMAT 1 inspection preserves precision-bearing MJD text and distinguishes commented TOA-shaped records from active records. Flags have validated arity; a following option cannot silently become a missing value. Negative numeric flag values are allowed. Unsupported active directives fail rather than being executed. The selected `.par` reader is metadata-only. These checks do not constitute a universal TEMPO/PINT parser or a timing-model engine.

### 7.2. Actual-input results

**Table 2. Supported-workflow results on the existing development collection.**

| Quantity | Result |
|---|---:|
| Residual exports | 136: 68 averaged and 68 full |
| Averaged rows | 20,235 |
| Full-export rows | 676,472 |
| Baseline source/residual-field summaries | 91 |
| Sensitivity ratios compared | 728 |
| Maximum relative discrepancy from prior audited ratios | 1.8705076748 × 10⁻¹⁴ |
| Software comparison tolerance | 10⁻¹¹ relative |
| Wideband timing files inspected | 76 |
| Active / commented TOA-shaped rows | 24,057 / 6,336 |
| Associated active-row/NTOA count matches | 76 of 76 |
| Input file records rehashed after execution | 288 |

The 91 summaries include unwhitened and provided-white processing variants. They are not 91 independent pulsars. Full and averaged exports overlap, and a white-residual column is not a new observation.

The software passes 76 regression tests covering analytic numerical controls, realistic synthetic input fixtures and failure behavior. Both actual-input commands were run twice from the frozen checkout. Five residual CSV/report files and three wideband CSV/report files reproduced byte-for-byte. Execution timestamps intentionally differ between manifests. The v2 schema differs from the historical CSV schema; agreement of 728 keyed ratios is not a claim of byte identity with the older artifacts.

The source is frozen in clean local Git commit `4f65315751ddb766eeafb07d32cf70b532703452`. A portable Git bundle was restored and passed the same 76 tests. The tested environment records Python 3.14.4, NumPy 2.5.4 and SciPy 1.18.1. The original prototypes remain unchanged and are not recommended library entry points.

The historical candidate-window query returned no rows in the supplied exports for MJD 56312.4–56312.9. This does not establish the nonexistence of every possible event in unavailable data; it does not verify the original orphan-pulse claim either. No new interval or favorable replacement candidate was selected.

### 7.3. What these results do not test

Ratio agreement establishes arithmetic compatibility under the selected settings. It is not a timing-model validation or a baseline forecast comparison. NTOA agreement is an input-consistency check, not proof of a correct observation selection. Arrival-time uncertainties and dispersion-measure estimates are never substituted for residuals.

The centered full-record smoother is descriptive. A causal forecasting implementation must cut history before feature construction and must ensure that no full-span timing/noise fit, calibration or preprocessing step transfers future information into the predictors. That implementation is not supplied by the current descriptive command.

## 8. External archival cohort reservation and access history

### 8.1. Institutional source and deterministic selection

The reserved distribution is the institutional Parkes Pulsar Timing Array Third Data Release, part 1, version 2, DOI 10.25919/j4xr-wp05, collection csiro:59374v2 [D1]. CSIRO metadata reports Creative Commons Attribution-ShareAlike 4.0 International licensing. The selected directory contains primary model filenames for 32 sources and matching primary timing filenames for 31.

The uploaded QSTF v2 manuscript already reports NANOGrav and EPTA use. We therefore did not presume that another split of the existing collection, or an unqualified switch to EPTA, would establish an untouched study. The external reservation uses the following metadata-only rule: retain every source with a primary timing/model pair in the selected institutional directory unless its normalized identifier appears in the frozen prior-local census.

That census covered 2,422 file paths and 207 bounded text files outside the raw-upload directory. Upload filenames were considered across alternate and template locations as well as top-level exports. Common B/J aliases were normalized under the explicit recorded map. This excluded 19 sources, including J0125−2327, which was represented in alternate/template files rather than the top-level residual catalog. J1741+1351 was locally represented and also lacked a primary timing file in the selected institutional directory.

**Table 3. Metadata-selected reservation; every source has a primary timing/model pair.**

| Source | Current designation |
|---|---|
| J0711-6830 | Provisional external candidate |
| J0900-3144 | Provisional external candidate |
| J1017-7156 | Provisional external candidate |
| J1045-4509 | Provisional external candidate |
| J1125-6014 | Provisional external candidate |
| J1446-4701 | Provisional external candidate |
| J1545-4550 | Provisional external candidate |
| J1603-7202 | Provisional external candidate |
| J1824-2452A | Provisional external candidate |
| J1902-5105 | Provisional external candidate |
| J1933-6211 | Provisional external candidate |
| J2129-5721 | Provisional external candidate |
| J2241-5236 | Provisional external candidate |

All 13 remaining sources were retained, without selecting on residual magnitude, noise ranking or QSTF performance. Filename separation is not proof of independent stochastic errors; common clocks, ephemerides and other shared processes still require treatment. The GitHub distribution was not substituted for the institutional files: corresponding sizes differ, and the available primary-file sets are not identical.

### 8.2. Input identity and the meaning of access

The selection intent was written and SHA-256 identified before selected-file transfer. The 26 timing/model file bodies were then streamed through SHA-256 without text-decoding, parsing, displaying or saving their contents. Transfers matched the published sizes, totaling 15,262,386 bytes. The manifest records the exact file hashes, repository file IDs and expected sizes.

These are computed SHA-256 hashes of file bytes. They are not published repository checksums, Git blob hashes or signed-URL authorization signatures. Future retrieval must reproduce them; a mismatch is a stop condition rather than permission to silently update a file.

The ledger explicitly states that outcome-bearing bytes were accessed. It separately states that measurement values and fitted parameters were not interpreted. No residuals, QSTF features or predictive scores from this cohort were computed. Full-span `.par` files were hashed for provenance only; their fitted values are not authorized forecast reference models or fixed priors.

Eighteen offline consistency checks verify the source rule, exclusion counts, hash links and recorded pre-transfer chronology. These are checks on the records, not independent proof of investigator ignorance. Local timestamps and hashes are not external registration or technically enforced blinding.

### 8.3. Unresolved exposure and eligibility

The local audit is bounded. Other PDF/archive contents, large skipped text, private notebooks and collaborator knowledge are not fully certified. Two earlier broad local-scan attempts were interrupted and are disclosed rather than treated as complete. The whole uploaded 35-page QSTF v2 paper was read for named-source evidence; that review does not substitute for all-paper coverage. Model pretraining exposure cannot be reconstructed.

No completed investigator declaration had been supplied at the manuscript checkpoint. The request to draft this paper is not interpreted as such a declaration. The machine-readable flags therefore remain false for untouched-cohort certification, author sign-off and permission to conduct the confirmatory comparison.

The selected data are archival. They could support a blinded historical forecast evaluation if eligibility, history and protocol requirements are satisfied. They are not newly acquired prospective observations. Template/calibration provenance and pre-origin model initialization still need a future-information audit. Hash identity does not establish causal data generation.

## 9. Application results retained within their demonstrated scope

### 9.1. Collider feature geometry

The prior CMS repair identifies nine bins from inclusive photonuclear D⁰ production at 5.36 TeV, HEPData 10.17182/hepdata.156822.v1 [D2]. It does not analyze the different coherent 5.02 TeV process cited in earlier text. Six selected features depend on three coordinates, and observer matrices are selected feature weights rather than independently calibrated detector channels.

For a specified path γ in input space, the calculated quantity is

$$
L_O[\gamma]=\int\sqrt{\dot\gamma^T G_O(\gamma)\dot\gamma}\,ds.
$$

(29)

The repaired continuous paths in original bin order have lengths 52.413199, 12672.722289 and 40074.505528 under the three selected weights. These are analysis-defined geometric lengths, not physical aging. Changing bin order changes the path. Ambient lower bounds, constrained surface routes and graph paths are not equated, and two eight-element surface optimizations remain unconverged.

The measured-bin integral carried forward from the CMS repair is 14.7982 mb, with 0.9005 mb under uncorrelated statistical propagation. Full systematic covariance is unavailable. Nine bins without that covariance support a descriptive geometry study, not a persuasive independent predictive claim. The separate 56-test CMS package remains the computational reference.

### 9.2. Galaxy and solar-metric claims

The repository halo-speed prescription and the printed ratio-potential prescription are operationally different models [W21]. The printed potential sign and power-law claim do not yield the stated flat rotation law. The repository form, designated H-C at commit `2e9c3c87797fd6d3aabc2b96d618601b46935c91`, is the operational choice for any future galaxy comparison; the incompatible H-P prescription is retired.

This choice is not observational validation. A new test requires externally constrained baryons, the measured projected stellar observable where appropriate and a held-out design. Circular speed cannot be substituted for projected dispersion. No such galaxy comparison is reported here.

The solar calculation remains conditional on its imposed metric [W29]. The internal capacity parameter cancels from the chosen temporal ratio, and the spatial metric is prescribed. Recovery of the corresponding orbit/precession calculation does not establish the independent source normalization that the broader theory requires.

### 9.3. Resonance, field simulation and vehicle analogies

The Blackwell–Beardsley resonance and field studies are retained as effective models [W01,W02]. Distinguishing 1 Hz from 2π rad s⁻¹ removes a units ambiguity. The identity h/ℏ = 2π does not select a physical frequency, and a constant internal information metric does not generate a nonzero oscillator curvature.

A coupled model can be written with positive inertias and an explicit potential,

$$
S_{\mathrm{osc}}=\int d\tau\left[
\frac m2\dot q^2+\frac J2\dot b^2
-\frac k2q^2-\frac{J\Omega_b^2}{2}b^2-\chi qb\right].
$$

(30)

Its modes depend on the supplied parameters. Generic coupling changes the frequencies. Resonance therefore remains an effective postulate unless the geometry supplies the dynamics and frequency independently.

The separately audited damped-wave reference does not turn a prescribed 5c center trajectory into measured propulsion. A positive quadratic field diagnostic is not an all-observer spacetime energy-condition test. Similarly, a virtual vehicle with imposed thrust law and feedback hover is a control simulation, not a force measurement [W22]. The Kerr-descent analogy uses a displayed baseline without a spin parameter; numerical reversals, clipping and step counts are not by themselves horizon or singularity diagnostics [W18]. Version-linked original repositories and the associated physical calibrations remain incomplete.

### 9.4. Material-response algebra

The Blackwell-channel material model is retained as a phenomenological map [W16]. Its four named subchannels coincide with one scalar in the base model, and the extra I parameter does not enter the displayed outputs. Substituting the printed control values—doping 0.1826, strain −0.038, pressure 23.6 GPa and disorder 0.49—gives

$$
A_B=0.38828,\quad C_{\mathrm{eff}}=3.30114677,
$$

$$
T_c=299.351871\ \mathrm K,\qquad
J_c=2.9461485\times10^7\ \mathrm{A\,m^{-2}}.
$$

(31)

These computed outputs do not reproduce the quoted 295 K and 2.56 × 10⁷ A m⁻² pair. They are not measurements of a superconducting sample.

At fixed loss L, a consistent inverse first uses

$$
C_{\mathrm{eff}}=
\frac{J_c+1.71\times10^6 L}{6.075\times10^6+9.5\times10^6 A_B}
$$

(32)

and substitutes it into the full temperature equation. For the separate illustrative target 295 K and 2.5 × 10⁷ A m⁻² at L = 0, the solution is A_B = 0.29860089 and C_eff = 2.80529824. The different target current density is stated explicitly. Four controls enter through three active combinations, so matching these outputs does not identify a unique material recipe. Experimental calibration and held-out material validation remain absent.

### 9.5. Optical and atmospheric proposals

Coherent intensity |ΣE_n|² and an incoherent sum Σ|E_n|² are different forward models [W05,W24]. A thresholded intensity surface or STL export is numerical geometry, not a pressure-bearing object. Under the stated single ideal-reflection law F = 2P/c, 20 kW gives approximately 1.334 × 10⁻⁴ N; one newton requires about 150 MW of intercepted power in that model. This is a conditional momentum budget, not a bound covering every cavity or optical-force architecture. The proposed load-bearing interpretation is unsupported by the specified model. A justified viewing mechanism and a separately specified force carrier would be needed for a hybrid display/tactile architecture.

The atmospheric studies propose data-fusion proxies [W08,W28]. No new forecast validation is supplied. Magnetic-baseline subtraction does not itself calibrate an energy or time-valued informational flux. The quoted synchronization, gravitational lag and 18–22-minute lead require independent records and timestamped forecasts. A prospective comparison against ordinary meteorological predictors remains deferred.

### 9.6. Cosmology and universal-transition language

The capacity inequality dE/dt > dΠ/dt alone does not determine cosmic acceleration. For example, E = exp(2Ht), Π = 1 and N = exp(−Ht), with H > 0 and a constant spatial scale factor, satisfy the proposed growth inequality while a proper-time reparameterization gives a static flat metric. A cosmological prediction needs scale-factor dynamics and observable light propagation, not a lapse ratio alone.

The equality Π/E = 1 is a normalization condition. Calling it a universal phase transition does not supply an order parameter or a calibrated dynamical response. Similar threshold language across modules does not constitute independent evidence for one physical mechanism.

## 10. The next scientific test: specified question, unfinished protocol

The proposed target is the absolute timing residual at a future observation, in seconds, relative to a timing solution frozen before that observation. For the reserved archival data, “future” means later than the eventual historical forecast origin; no new observing campaign is asserted. It is not T_Q, R_Q, a future QSTF coordinate or a rank derived from the predictor itself. The question is whether the identical timing/noise baseline gains predictive accuracy when augmented with causal QSTF history features.

A valid implementation must exclude future information from the timing solution and noise fit as well as from smoothing. Development and leakage testing can use the existing explored collection or mocks. Future-value perturbation tests should leave pre-origin features and fitted training artifacts unchanged. These tests are requirements for the next implementation, not completed results of this paper.

The confirmatory cohort still needs exposure declarations and eligibility review. The forecast origin, horizon and observation-selection rule are not fixed. A strong baseline with justified white/red/chromatic noise treatment is not implemented. Training/tuning rules, one primary score, source/epoch aggregation and dependence-aware uncertainty remain undecided. The success/failure threshold and feasibility assessment are therefore not invented in this manuscript.

After those choices and author approval, the full protocol must be externally registered before confirmatory outcome inspection. Preregistration makes the distinction between planned and exploratory analysis explicit [R4]; it does not reconstruct missing access history. The single primary comparison should then be run as prescribed, with a negative or imprecise result reported under the same rule as a positive result.

Even success would establish predictive utility under the tested conditions. It would not independently identify physical time dilation, informational gravity or a common mechanism across the other applications.

## 11. Reproducibility, coverage and limitations

The verification record is deliberately separated by component. The historical cross-paper notebook contains 44 named checks, including counterexamples; a passing counterexample check means an earlier claim failed. The shared repair core has 40 passing tests, the CMS repair has 56, and the v1.1 bridge supplement adds 20 targeted checks. The QSTF workflow has 76 regression tests. The cohort record has 18 offline consistency checks. These counts are neither independent observations nor a pooled validation score.

The principal carried-forward mathematical results were not all rerun merely to write this paper. They are linked to their existing verification records. Manuscript preparation adds no candidate-cohort model fitting or new physical experiment. The paper-source manifest fixes the exact local evidence files consulted for this draft.

Several limitations remain substantive. The full original nonminimal ODIM-U action has not received a joint state/metric/reference variation. The radial observer is prescribed, not a closed dynamical source. No independent source-normalized weak-field derivation is supplied. Complete systematic covariance for the CMS construction is unavailable. Some long papers retain uncertified pages, and version-linked original application repositories are missing or unverified. Contributor review, a full bibliography/priority audit and legal review are unfinished.

The present documents also do not establish a final standalone Foundry Core paper, a finished geometry-only ODIM Core paper or a complete focused QSTF derivation paper. Their relevant definitions and repaired results are assembled here without declaring those separate projects complete.

## 12. Discussion

The strongest completed result is the separation of mathematical consistency from physical inference. Observer dependence has an explicit statistical meaning in a declared measurement channel. Feature geometry can be computed reproducibly, and effective dynamics can be checked against their written functionals. None of these constructions requires a claim that an analyst-selected weight changes spacetime.

The QSTF reproduction is informative because it localizes the earlier software problem. The 728 ratios were not generally corrupted by arithmetic. Their close agreement after replacing the parser/export architecture shows that numerical compatibility and workflow integrity are different properties. Fail-closed readers, import safety and deterministic report generation improve the reliability of the calculation without validating its physical interpretation.

The radial work makes a similar distinction. Correct variations and a discrete energy identity are stronger statements than an appealing fitted profile. Yet the dissipation law belongs to a fixed-source gradient model. It does not establish a covariant source theory, and a finite-window inverse-radius fit does not fix the gravitational mass coefficient.

The cohort reservation moves the empirical program beyond a generic call for more data. It specifies sources and exact byte identities without inspecting their measurement values. It also exposes the part that cannot be solved by a script: the prior knowledge of the investigators and advisers. Treating that unknown honestly is part of the result, not a defect to be hidden by calling the cohort untouched.

The research priority is now narrower. A registered, independently evaluated predictive comparison could establish practical utility or provide a reason to abandon a selected parameterization. A separate gravitational project could attempt the missing source-normalized derivation. Expanding the range of applications before either result would add proposed connections without strengthening the common physical claim.

## 13. Conclusion

The ODIM/Foundry program can presently be stated as a repaired research program in observer-dependent information geometry, with explicitly defined residual diagnostics and conditional effective models. The work corrects transformations, action variations and numerical operators; it also narrows interpretations that the calculations do not establish.

A frozen supported-format QSTF workflow now reproduces the existing exploratory ratios and generated reports under a tested contract. An external 13-source archival cohort has been reserved, with 26 exact input hashes and a documented task-local access history. Unknown investigator exposure remains unknown, and no confirmatory analysis is authorized by the reservation.

The next advance must add evidence not guaranteed by the definitions: an out-of-sample predictive comparison under a complete registered protocol, or an independently source-normalized gravitational derivation. Neither is claimed here.

## Author contributions, AI assistance and declarations

**Attribution and review.** The underlying research program and source manuscripts are attributed to David E. Blackwell. The resonance and three-dimensional field studies are joint work with Ian Beardsley and are credited as such. Final authorship, contributor roles and approval of this synthesis require human agreement; no approval is inferred from this draft.

**AI assistance.** Academia Co-scientist assisted with source comparison, proposed mathematical repairs, code generation, computational verification, metadata-based cohort preparation and manuscript drafting. Human authors must review the mathematics, citations and code before submission and remain responsible for the scientific claims. This disclosure is not an investigator exposure declaration.

**Funding and competing interests.** Final author-supplied statements are required before submission; none are invented here.

**Data and software.** Primary datasets retain their institutional attribution and licensing. The clean software commit, machine-readable verification records and cohort manifest are identified in Appendix A. A local Git freeze and workspace archive are not a public software deposit. No new public DOI is asserted for the repair packages.

**Ethical scope.** Peaceful-use intent [W23] is retained as an author preference. It does not revoke existing licenses, establish legal enforceability or supply scientific evidence for a device. No new human-exposure experiment is proposed.

## Acknowledgments

The author acknowledges the observational collaborations and data custodians whose records underlie the source studies. The collaborative contributions of Ian Beardsley are retained without presuming approval of the present wording. The author's dedication to Ashley and family is respected without using personal commitment as evidence for a physical hypothesis.

## Appendix A. Evidence and artifact map

All locations below are relative to the workspace's `co-scientist-outputs/` directory. The companion `paper_sources.json` records full paths and SHA-256 hashes at manuscript preparation. Existing archives are preserved rather than silently rebuilt as this paper.

| Record | Location and evidentiary role |
|---|---|
| Earlier consolidated synthesis | `unified-research-audit/unified_manuscript.md`; v1.1 mathematical and cross-domain scope |
| Corpus and change record | `unified-research-audit/corpus_inventory.md` and `audit_and_change_ledger.md`; source versions, coverage and dispositions |
| Cross-paper calculations | `unified-research-audit/cross_paper_results.json`; historical 44-check/core records |
| v1.1 bridge calculations | `unified-research-audit/v1.1/bridge_verification.json`; 20 checks and terminal diagnostics |
| QSTF software results | `qstf-workflow-v2/validation_results.json` and `software_freeze.json`; counts, comparisons and source identity |
| Frozen QSTF source | `qstf-workflow-v2/software/`; Git commit 4f65315751ddb766eeafb07d32cf70b532703452 |
| Candidate source/input identity | `qstf-confirmatory-cohort-v1/cohort_manifest.json`; all 32 decisions and 26 exact hashes |
| Selection chronology | `qstf-confirmatory-cohort-v1/selection_before_transfer.json`; pre-transfer intent |
| Access and local evidence | `qstf-confirmatory-cohort-v1/outcome_access_history.json` and `local_source_audit.json`; disclosed access and bounded census |
| Human exposure status | `qstf-confirmatory-cohort-v1/author_access_declaration.md`; uncompleted form, not consent |
| Remaining scientific gates | `qstf-workflow-v2/next_test_gate.md`; current protocol decisions and exclusions |

To reproduce the supported software checks from the workspace root, run:

```bash
python3 co-scientist-outputs/qstf-workflow-v2/software/qstf_cli.py self-test
```

The two real-input commands and bundle-restoration instructions are in the software README. They require new output directories and the existing uploaded development inputs. They do not produce a confirmatory forecast. The separate cohort verifier checks records offline and must not be confused with a command to unblind the reserved data.

## Appendix B. Short derivations and restrictions

### B.1. Information contraction

For an input score u(z) and parameter-independent observation channel, the output score is E[u∣y]. Thus E[uuᵀ] − E[E(u∣y)E(u∣y)ᵀ] is an expected conditional covariance and is positive semidefinite, subject to the regularity conditions needed to exchange derivatives and integrals. This establishes the stated matrix contraction without requiring an invertible observer map.

### B.2. Indefinite Part II gradient block

At Π = E = 1, the quadratic gradient matrix for Π and E is

$$
H_{11}=1+2\gamma,\quad H_{12}=H_{21}=-2\gamma,\quad H_{22}=-1+2\gamma.
$$

Its determinant is −1. Hence one gradient direction is negative for every γ. A claim about a constrained second variation would require the constraints and admissible variations to be supplied; it is not established by changing the interpretation of this matrix.

### B.3. Discrete energy identity

For the fixed quadratic energy, the update implies Hd + Hf^n − b = −Md/Δt. Expanding the energy difference as dᵀ(Hf^n − b) + dᵀHd/2 immediately gives Eq. (26). Time-dependent forcing adds work and invalidates use of the fixed-b identity as an unconditional total-energy law.

### B.4. Why a duration unit is insufficient

Equation (11) acquires duration units because a dimensionless weight is integrated against dt. Any positive dimensionless weighting function can define such a duration-valued functional. Identifying one of them with physical proper time requires an independently specified observation map and clock comparison. Dimensional consistency is necessary but cannot select the physical interpretation.

## References

### Established mathematical and methodological references

**[R1]** Zamir, R. (1998). A proof of the Fisher information inequality via a data processing argument. *IEEE Transactions on Information Theory*. https://doi.org/10.1109/18.669301.

**[R2]** Lindblad, G. (1975). Completely positive maps and entropy inequalities. *Communications in Mathematical Physics*, 40, 147–151. https://doi.org/10.1007/BF01609396.

**[R3]** Gourgoulhon, É. (2012). *3+1 Formalism in General Relativity: Bases of Numerical Relativity*. Lecture Notes in Physics. https://doi.org/10.1007/978-3-642-24525-1.

**[R4]** Simmons, J. P., Nelson, L. D., and Simonsohn, U. (2020, online publication). Pre-registration: Why and how. *Journal of Consumer Psychology*. https://doi.org/10.1002/jcpy.1208.

### Primary dataset identifiers

**[D1]** CSIRO Data Access Portal. *Parkes Pulsar Timing Array Third Data Release (part 1 of 2)*, version 2, collection csiro:59374v2. https://doi.org/10.25919/j4xr-wp05. File identities are fixed in the cohort manifest; institutional metadata reports CC-BY-SA 4.0 licensing.

**[D2]** CMS Collaboration. HEPData record 156822, version 1, Tables 2–4, inclusive photonuclear D⁰ production at 5.36 TeV. https://doi.org/10.17182/hepdata.156822.v1. Identity and uncertainty scope carried forward from the preceding CMS audit.

### Authored-source register

The following W labels preserve the version-resolved source inventory. Duplicated publication records are not independent confirmations. Source titles retain their historical claims; inclusion in this bibliography does not endorse those claims. The full bibliography/priority audit remains unfinished.

**[W01]** Blackwell, D. E., and Beardsley, I. *Three-Dimensional Simulation of Informational Warp-Bubble Dynamics: A Numerical Exploration of the ODIM-U / Beardsley Unified Framework*. https://doi.org/10.5281/zenodo.20028584.

**[W02]** Blackwell, D. E., and Beardsley, I. *Informational Geometry, the 2π-Hz Resonance, and Warp-Drive Dynamics Without Exotic Matter*. https://doi.org/10.5281/zenodo.19864167.

**[W03]** Blackwell, D. E. *The Hillbilly Frontier: The Storm-Chaser's Guide to the Observer-Dependent Universe*. Version DOI: https://doi.org/10.5281/zenodo.19531294.

**[W04]** Blackwell, D. E. *Observer-Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data*. https://doi.org/10.5281/zenodo.19393462.

**[W05]** Blackwell, D. E. *Holagraph Slabs: Engineering the Geometry of Empty Space*. https://doi.org/10.5281/zenodo.19261796.

**[W06]** Blackwell, D. E. *Storm-Chaser Physics: The Blackwell Channel and the Emergence of Room-Temperature*. https://doi.org/10.5281/zenodo.19227817. Duplicate publication record; see W16 and the source inventory.

**[W07]** Blackwell, D. E. *The Hillbilly TOE Foundry: A Projection-Capacity Framework for Emergent Time and Observer-Dependent Physics*. https://doi.org/10.5281/zenodo.19117110.

**[W08]** Blackwell, D. E. *Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime and Its Application to Atmospheric Anomaly Prediction*. https://doi.org/10.5281/zenodo.18240756.

**[W09]** Blackwell, D. E. *Blackwell Information Metric Unification ODIM U v3 0*. https://doi.org/10.5281/zenodo.18240974.

**[W10]** Blackwell, D. E. *The Ontological Decoherence-Information Metric Unified Framework: Where Gravity, Time, and the Bent Shape of the World Rise from One Quiet Scalar of Quantum Estrangement*. https://doi.org/10.5281/zenodo.17930969.

**[W11]** Blackwell, D. E. *QSTF v1.0: The Quiet Scalar Time Framework—Where Proper Time Rises from Estrangement and the Stillness Between Pulses*. https://doi.org/10.5281/zenodo.18973490.

**[W12]** Blackwell, D. E. *Observer-Dependent Proper-Time Dilation in Pulsar Timing Arrays v2.0*. https://doi.org/10.5281/zenodo.19013019.

**[W13]** Blackwell, D. E. *The Observer-Dependent Information Metric (ODIM): Unifying Quiet Scalar Time, Information-Metric Structure, and Emergent Gravity*. https://doi.org/10.5281/zenodo.19025713.

**[W14]** Blackwell, D. E. *The Observer-Dependent Information Framework: A Unified Overview of ODIM, QSTF, ODIM-U, and the Hillbilly TOE Foundry*. Academia record 165236800. https://www.academia.edu/165236800.

**[W15]** Blackwell, D. E. *Hillbilly TOE Foundry: A Projection-Capacity Framework for Emergent Time and Observer-Dependent Physics*. https://doi.org/10.5281/zenodo.19198912.

**[W16]** Blackwell, D. E. *Storm-Chaser Physics: The Blackwell Channel and the Emergence of Room-Temperature Superconductivity*. https://doi.org/10.5281/zenodo.19227817.

**[W17]** Blackwell, D. E. *The Boundary Regime: A Geometric Reading of CMS D⁰ UPC Data*. https://doi.org/10.5281/zenodo.19244679.

**[W18]** Blackwell, D. E. *The Stress-Strain of Spacetime: A Comparative Analysis of Ontological Failure in Observer-Dependent Metrics*. https://doi.org/10.5281/zenodo.19340277.

**[W19]** Blackwell, D. E. *Observer-Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data*. https://doi.org/10.5281/zenodo.19393462. Duplicate publication record; see W04.

**[W20]** Blackwell, D. E. *The Realization Principle: Where Geometry, Time, and Physical Law Are Forged from Capacity and Expansion*. https://doi.org/10.5281/zenodo.19476487.

**[W21]** Blackwell, D. E. *The Hybrid Capacity-Expansion Framework for Galactic Dynamics: A Unified Geometric Origin for Dark-Matter Phenomenology*. https://doi.org/10.5281/zenodo.19503559.

**[W22]** Blackwell, D. E. *Quiet Scalar Vehicle Bubble Engine*. https://doi.org/10.5281/zenodo.19701159.

**[W23]** Blackwell, D. E. *Information-Bubble Peaceful-Use License (IBPUL-X.1)*. Academia record 165954367. https://www.academia.edu/165954367.

**[W24]** Blackwell, D. E. *Holagraph Slab v2.0: Wide-Footprint, Max-Stable Volumetric Light Bowl With Full 3D TIM Solidification and STL Export*. https://doi.org/10.5281/zenodo.19807411.

**[W25]** Blackwell, D. E. *Hillbilly Frontier Physics II: Nonlinear Informational Dynamics and the Birth of the Schwarzschild Falloff*. https://doi.org/10.5281/zenodo.21881077.

**[W26]** Blackwell, D. E. *Hillbilly Frontier Physics III: Dynamic Informational Geometry and the Moving Storm*. https://doi.org/10.5281/zenodo.21973023.

**[W27]** Blackwell, D. E. *The Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime from a Relative Entropy Action, 12/14/2025*. https://doi.org/10.5281/zenodo.18766134. Retrieved PDF duplicates the W09 v3.0 text despite the catalog title.

**[W28]** Blackwell, D. E. *Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime from a Relative Entropy Action and Its Application to Entropic Foundations for Advanced Weather and Atmospheric Anomaly Prediction in the Ashley Dawn Core*. https://www.academia.edu/145997056/Math_2_5_. Title restored from the uploaded PDF; catalog label “Math 2 5-”.

**[W29]** Blackwell, D. E. *Hillbilly Frontier Physics and the Realized Solar Metric: A Capacity-Expansion Derivation of Mercury's Orbit*. https://doi.org/10.5281/zenodo.21877361.
