# QSTF v2.0 — mathematical and scientific audit

**Document:** *Observer-Dependent Proper-Time Dilation in Pulsar Timing Arrays*, David E. Blackwell; uploaded as `The_Quiet_Scalar_Time_Frameworkv2.0.pdf` (35 pages).

**Audit date:** 17 November 2026. Page numbers below are PDF page numbers, matching the printed numbering.

## Verdict

The manuscript defines a residual-weighted time statistic that could be investigated as an exploratory diagnostic. **As written, it does not establish physical proper-time dilation, a three-dimensional temporal manifold, or a new pulsar species.** Several central claims fail internal mathematical checks, independently of whether the underlying observations are real.

The most immediate blockers are an inconsistent orphan coordinate triple, an incorrect calendar date, a smoothing kernel that is not the stated Hann window, and a geometric construction whose three coordinates are algebraically dependent. These need correction before interpreting the reported patterns.

This assessment distinguishes **demonstrated errors**, **unsupported inferences**, and **unverified empirical results**. It is not a finding of misconduct or a determination that the underlying observations do not exist.

## Scope and limits

All 35 pages were read, including Appendices A–F. The displayed kernel, boost, geometry, orphan coordinates, and date were also checked in page images. Arithmetic and date conversions were independently calculated. The critique below uses the manuscript's definitions and mathematical consequences, not unverified outside literature.

No timing files, fitted residuals, implementation, computed catalog, or clustering outputs accompanied this request. Consequently, this is **not a rerun of the NANOGrav/EPTA analysis**. Bibliographic authenticity and exact reference metadata were not independently checked; the reference list should not be described as verified. The existing warp-bubble mini-app was not changed.

## Priority findings

### 1. The orphan coordinates violate the defining identity

**Location:** §4.5, p. 21; repeated in §7, p. 26, and Appendix C, p. 32.  
**Severity:** Major · **Confidence:** High · **Type:** Demonstrated numerical inconsistency.

> The orphan pulse sits at:
> ratio 2.732
> τ 1.4256
> span 0.651

The intended use is clear: a distinctive point is compared with established clusters. But §2.3.3 defines `ratio = τ/span`, whereas the listed values give:

```text
1.4256 / 0.651 = 2.18986175115, not 2.732
2.732 × 0.651 = 1.778532, not 1.4256
1.4256 / 2.732 = 0.521815519766, not 0.651
```

This is too large a discrepancy to be rounding. If τ and span use different time units, the manuscript must supply and apply their conversion; independent axis normalization would also need to be declared. If these are averages rather than a single observation, averaging ratios separately can break the identity, but the manuscript explicitly presents the triple as one event's coordinates.

**Fix:** Replace the triple everywhere with values regenerated from a single source record, label both time units, and add an automated `ratio × span = τ` tolerance check before recomputing its distances and classification. Do not choose which number to change without the source record.

### 2. The orphan's date and duration do not reconcile

**Location:** §7.2, pp. 26–27; Appendix D.2, p. 32.  
**Severity:** Major · **Confidence:** High · **Type:** Demonstrated date error; unresolved duration provenance.

> MJD 56312.4 – 56312.9
> (corresponding to approximately 2013-07-14 UTC)

Using the MJD epoch, 1858-11-17, these numerical dates correspond to **2013-01-20 09:36–21:36**, a 12-hour interval, not 14 July. This calendar calculation treats the numerical MJD as UTC; the actual timing-file time scale must still be identified. Ordinary timing-scale differences cannot explain the roughly six-month discrepancy.

The interval width is 0.5 day, while the reported span is 0.651 with no unit. If 0.651 means days and this interval bounds the observation, it is inconsistent. Without units and source records, that second issue cannot be resolved.

**Fix:** Correct the date after checking the original time scale, and add the exact pulsar identifier, release, file names, backend/receiver flags, TOA selection, and span units immediately after §7.2. Replace the claim of an independently reproducible event with a provisional candidate until those records reproduce the coordinates.

### 3. Three displayed axes are only two independent quantities

**Location:** §2.6, p. 8; §2.14, p. 11.  
**Severity:** Major · **Confidence:** High · **Type:** Demonstrated structural error.

> QSTF produces three independent temporal quantities:

For an individual observation, let `r = ratio`, `s = span > 0`. The manuscript's definition imposes:

`τ = rs`.

All valid triples therefore lie on a two-dimensional constraint surface in the three-axis plotting space. Its differential is `dτ = s dr + r ds`. The plotted ambient space can be three-dimensional, but the coordinates are not independent and do not give a three-dimensional intrinsic manifold.

This distinction does not prevent a useful visualization or clustering exercise. It does invalidate independence claims and requires care when counting independent evidence. A nonlinear two-dimensional surface can still have a covariance matrix with three nonzero eigenvalues, so ordinary PCA rank alone would not repair or disprove this argument.

**Fix:** Rewrite “three independent temporal quantities” as “three plotted coordinates constrained by τ = ratio × span,” and replace the intrinsic 3-manifold interpretation with a constrained feature-space description. If geometry on the surface is intended, explicitly derive its induced metric.

### 4. The printed Hann kernel weights the window incorrectly

**Location:** §2.1.1, p. 5; Appendix F.1, pp. 33–34; compare Appendix A.1, p. 30.  
**Severity:** Major · **Confidence:** High · **Type:** Demonstrated formula/method inconsistency.

> In QSTF v2.0, the default kernel is a Hann window:

For `j = −k,…,k`, the printed formula is proportional to `1 − cos(πj/k)`. It assigns **zero weight to the central sample** and maximum weight to the endpoints. A centered Hann taper on those same indices is proportional to `1 + cos(πj/k)`, with maximum center weight and zero endpoint weights.

For example, at `k = 2`:

```text
Printed normalized weights:  [1/3, 1/6, 0, 1/6, 1/3]
Centered Hann weights:       [0,   1/4, 1/2, 1/4, 0]
```

Appendix A.1 instead prints a uniformly weighted sum, introducing a third implementation possibility. None of these discrepancies can be settled from the PDF alone. A discrete convolution also does not, by itself, specify a differentiable function on irregular observation times.

**Fix:** Replace the kernel with the normalized centered formula if Hann smoothing was intended, identify what the actual code used, and rerun dependent outputs if it differed. Add the window width, edge handling, treatment of irregular sampling and gaps, and continuous-time interpolation rule after §2.1.1; make Appendix A match.

### 5. The stated noise interpretation reverses the model's direction

**Location:** §§2.3–2.5, pp. 6–7; §5.6, pp. 23–24.  
**Severity:** Major · **Confidence:** High · **Type:** Internal equation–interpretation contradiction.

> Noise stretches time.
> Clarity compresses it.

Write the integrand as `f(S) = S_REF B(S)/S`. Under the intended positive parameters `S_REF > 0`, `w > 0`, `BOOST_FACTOR > 1`, the printed boost has `B > 0` and `B′ < 0`. Thus:

`f′(S) = S_REF [S B′(S) − B(S)] / S² < 0` for `S > 0`.

Increasing the smoothed residual magnitude decreases the integrand, holding the other inputs fixed. Earlier text on p. 7 correctly describes that direction. The later quoted interpretation reverses it. This does not rule out an empirical ordering between heterogeneous datasets: unequal windows, normalization, or residual distributions could change group summaries. It means that ordering cannot be explained by this simple causal claim.

**Fix:** Rewrite the quoted passage as “At fixed reference level and boost parameters, smaller smoothed residual magnitudes produce larger QSTF time weights.” Add matched-data comparisons before assigning a physical explanation to cross-dataset rankings.

### 6. “Zero boost” is not defined consistently

**Location:** §2.4, p. 7; §§5.1 and 5.4, pp. 22–23; Conclusion, p. 24.  
**Severity:** Major · **Confidence:** High · **Type:** Parameter ambiguity with analytic consequences.

> This ordering persists even when the boost is reduced to zero.

For the printed formula `B = 1 + (F−1)/(1+exp((S−S_quiet)/w))`, **no added amplification is F = 1**, giving `B = 1`. Setting `F = 0` instead changes B to a suppression function and contradicts the stated parameter range `F > 1`. The PDF does not establish which operation was performed.

Even with `B = 1`, the weight remains `S_REF/S`; this retains residual dependence. Turning off the added boost therefore does not normalize away noise or establish a residual physical signal. Also, span is independent of the boost, so the entire three-coordinate cloud cannot collapse to the origin solely by changing boost.

**Fix:** Define `a = F−1 ≥ 0`, call `a = 0` the unamplified baseline, and report exactly which baseline was run. Remove claims that this operation removes noise or makes all coordinates approach zero; recompute the comparison if the implementation used F = 0.

### 7. Three different mathematical objects are called curvature

**Location:** §§2.8–2.9, p. 9; §2.14, pp. 11–12.  
**Severity:** Major · **Confidence:** High · **Type:** Demonstrated geometric misidentification.

> This allows backend-dependent behavior to be expressed as temporal curvature.

For the stated constant diagonal ambient metric, `det(g) = w_r w_τ w_s` is a constant, not a spatially varying measure that can distinguish the island from the orphan. The manuscript later correctly states that the Christoffel symbols vanish in these coordinates. The associated ambient Riemann curvature is also zero.

The later Hessian of a point-density estimate can describe density ridges and valleys in a specified coordinate system. It is not the curvature tensor of that metric. The later definition therefore does not validate the earlier determinant definition. A constrained data surface could have its own induced geometry, but that is a different calculation and is not supplied.

**Fix:** Remove `K = det(g)` as a curvature definition, and rename the later quantity “density Hessian in standardized feature coordinates.” Add the density estimator, bandwidth, coordinate scaling, and actual numerical Hessians if density morphology is retained as a result.

### 8. Backend dependence of a statistic is not a proper-time measurement

**Location:** §2.5, p. 7; §5.4, p. 23; Conclusion, p. 25.  
**Severity:** Major · **Confidence:** High · **Type:** Unsupported physical inference.

> This faint residual ordering may be the first hint
> that proper time carries an observer-dependent component
> even when noise is normalized away.

The defensible intended claim is that an explicitly residual-dependent functional changes across measurement systems. The manuscript also repeatedly disclaims a change to spacetime, which is an important limit. Nevertheless, the quoted passage makes a physical inference that is not derived from the statistic: no supplied measurement equation or independently tested prediction identifies this integral with physical elapsed proper time.

An immediate identifiability problem is visible internally: multiplying `S_REF` by a constant multiplies both τ and ratio by that constant. These coordinates need a fixed, justified calibration before absolute “dilation” magnitudes have an observational interpretation.

**Fix:** Replace the quoted inference with “Residual-weighted QSTF summaries differ between observational subsets; these differences have not been identified with physical proper-time dilation.” Use a distinct symbol such as `T_Q` and define its reference calibration. Retain a physical claim only after supplying a measurement model and a prediction tested against an appropriate null.

### 9. Distances and dominant axes depend on arbitrary units

**Location:** §§2.8, 2.11 and 2.16, pp. 9–13; §§3.5–3.6, p. 17.  
**Severity:** Major · **Confidence:** High · **Type:** Undefined feature scaling.

> The orphan pulse is compared to all pulsar centroids
> using Euclidean distance in temporal space.

Ratio is dimensionless; τ and span have time units. Converting their units from days to seconds changes their numerical sizes by 86,400 and can change unstandardized distances, K-means assignments, covariance eigenvectors, and normalized direction vectors. The manuscript names metric weights but does not give their values, units, estimation, or relationship to the Euclidean distances actually used.

**Fix:** Add a fixed feature transformation and metric before §3.5, including reference scales, fitted weights, and any log transform. Repeat clustering and orphan-distance calculations under declared alternative scalings. Do not interpret an unscaled “balanced triad” as evidence of a physical mixed-time state.

### 10. Stability and fixed-point claims are not demonstrated

**Location:** §§2.10 and 2.15–2.17, pp. 9–14.  
**Severity:** Major · **Confidence:** High · **Type:** Unsupported mathematical inference.

> This is the mathematical proof of the orphan’s uniqueness.

The stability criterion uses a derivative matrix and a threshold of one without dimensionless inputs/outputs or a specified norm. Backend labels are categorical, so derivatives with respect to “backend” require a defined comparison rather than an ordinary continuous derivative. The Jacobian with respect to `S_smooth` also needs a declared perturbation: S is a time series/function, not generally one scalar input.

Separately, the manuscript names an abstract flow `F` but gives no fitted vector field, numerical derivatives, equilibrium calculation, or eigenvalues. An isolated point is not by itself evidence of a non-hyperbolic fixed point. Ordering by backend category also does not create a physical evolution law.

**Fix:** Remove the uniqueness “proof,” neutral-stability classification, and non-hyperbolic fixed-point claim. Replace them with explicit finite-difference sensitivity comparisons on dimensionless features; if a dynamical analysis is retained, add the estimated flow and its linearization at a verified equilibrium.

### 11. The inverse-residual integral needs safeguards and units

**Location:** §§2.2–2.4, pp. 5–7; Appendix E, p. 33.  
**Severity:** Major · **Confidence:** High · **Type:** Undefined numerical boundary case and dimensional interpretation.

> This is a monotonic, non-oscillatory function.
> It measures the total informational drift accumulated since the start of the observation.

For `S > 0`, the main time-weight integral is well defined, and its final units check is correct if the stated units are used. At `S = 0`, division by S is undefined; very small S can dominate the integral. The paper provides no positive lower bound, floor policy, treatment of zero-span groups, or sensitivity analysis for these cases. A short span alone does not cause a divergent ratio, since ratio is an average of the weight over that span.

Also, the separately defined “phase” `ϕ = ∫ S dt` has units of time squared, while `Γ = dϕ/dt = S` has units of time. They are valid defined quantities, but calling them a phase and a decoherence rate does not establish the usual dimensionless phase or inverse-time rate interpretation.

**Fix:** Add explicit validation for `span > 0`, strictly positive S or a disclosed regularization, and integral sensitivity to the floor and window. State units for ϕ and Γ; rename them accumulated residual magnitude and residual magnitude unless a physical normalization is derived.

### 12. The results cannot yet be independently reproduced

**Location:** §§3–4, pp. 14–21; Appendices D–E, pp. 32–33.  
**Severity:** Major · **Confidence:** High · **Type:** Missing evidence in the supplied document.

> All datasets undergo the same preprocessing steps,
> ensuring that differences in the manifold
> reflect the sky and the instruments —
> not the analyst.

The manuscript supplies equations and pseudocode, but not the numerical settings needed to reproduce them: exact EPTA release, selected source files, observation-grouping definition, smoothing width, clipping threshold, reference calibration, boost parameters, quadrature/gap policy, or clustering configuration. “Same preprocessing” cannot establish that confounding is absent, especially when sample selection, noise, and time coverage differ.

The PDF contains no computed scatterplots, centroid table, membership list, distance distribution, or reported uncertainty supporting the asserted taxonomy. Appendix B is a descriptive backend table, not those outputs. Choosing four K-means groups supplies four labels by construction; their physical meaning needs separate validation. A point far from the centroids is not sufficient evidence of a fifth species. The document also alternates between per-observation points and per-pulsar centroids without a fully specified aggregation rule.

**Fix:** Add a machine-readable catalog with source IDs, grouped time limits, TOA counts, units, input settings, ratio, τ, span, and provenance; supply executable code and versions. Report centroids, feature scaling, K selection/stability, and anomaly thresholds before retaining taxonomy or species claims. For backend effects, add matched-pulsar/overlapping-epoch comparisons and a null experiment that runs the full pipeline on simulated residuals with no added QSTF physics.

### 13. Backend-removal behavior does not rule out artifacts

**Location:** §4.2, pp. 19–20.  
**Severity:** Major · **Confidence:** High · **Type:** Unsupported validation inference.

> This proves that the manifold is not an artifact —
> it is a structural map of how the universe is heard.

Removing a dataset component can remove a feature whether that feature is astrophysical, instrumental, or created by selection. This is especially relevant because the manuscript explicitly labels its strongest features backend artifacts elsewhere. The removal test can identify which records support a structure; it cannot, by itself, establish its physical origin.

**Fix:** Rewrite the quote as “Backend-removal tests identify which observational subsets support each feature; they do not distinguish instrumental structure from physical effects.” Add sample-count-matched removal controls and matched-epoch comparisons before drawing a stronger inference.

## What can be retained

- **A defined exploratory statistic:** once smoothing and numerical policies are fixed, `T_Q = ∫ S_REF B(S)/S dt` can be evaluated as a residual-weighted duration.
- **A useful internal check:** `ratio × span = T_Q` is an automatic integrity test for each original observation record.
- **Instrument sensitivity as a research question:** comparing this statistic across backend/pipeline subsets may be informative, without identifying it with a change in physical proper time.
- **An outlier candidate, conditionally:** the orphan can be retained as a candidate only after its source, coordinates, and date reconcile. Its current description is not enough to confirm or refute the underlying event.

## Recommended repair order

1. **Resolve source records.** Identify the orphan's pulsar/files and reconcile its date, units, and three coordinates.
2. **Freeze the implementation.** Settle the kernel, baseline boost, gap handling, zero/floor policy, and all numerical parameters.
3. **Recompute the catalog.** Validate positive spans, finite integrals, and the coordinate identity on every record.
4. **Correct the mathematical framing.** Use a constrained feature space; separate density morphology from metric curvature; remove uncomputed stability and flow claims.
5. **Test the empirical claims.** Use matched observational subsets and full-pipeline null simulations; quantify clustering and anomaly stability.
6. **Revise the conclusions last.** Present a residual-weighted diagnostic unless an independent physical prediction is established. Check every reference against its source before submission.

**Suggested replacement framing:**

> We define a residual-weighted duration statistic and examine its dependence on observational pipeline and backend. Its plotted coordinates obey an algebraic constraint, and the resulting patterns are treated as descriptive features rather than evidence for additional temporal dimensions or physical proper-time dilation. Candidate outliers require source-level verification and sensitivity testing before astrophysical interpretation.

## Audit boundary

The corrections above do not show that every reported empirical pattern is false. They show that the present document does not support the physical and taxonomic conclusions it attaches to those patterns. Resolving the mathematical errors and providing the actual analysis products is necessary before those conclusions can be reassessed.

<details>
<summary>Review routing</summary>

Action: Review. Document type: Academic paper. Scope: Full manuscript. Maturity: Near-complete prose; empirical reporting incomplete. Grounding: pulsar-timing residual analysis and mathematical consistency. Loaded versioned writing guidance: SKILL.md @2026-05-20a; actions/review.md @2026-05-12a; doctypes/academic-paper/doctype.md @2026-05-19a; format.md @2026-10-26a; memory.md @2026-05-19a. PDF and About-document guidance also consulted. No external literature verification was performed.

</details>
