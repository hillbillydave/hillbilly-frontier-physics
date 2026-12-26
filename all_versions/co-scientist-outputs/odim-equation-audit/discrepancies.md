# Equation verification and discrepancy list

## Scope and principal result

**Paper:** David E. Blackwell, *Observer-Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data* (2026). The requested [concept DOI](https://doi.org/10.5281/zenodo.19393461) resolves to [version v1.0, DOI 10.5281/zenodo.19393462](https://doi.org/10.5281/zenodo.19393462). Page references below mean physical PDF pages, not the restarted printed pagination.

**Implementation audited:** [time_engine repository, commit 17d42ab6bdc7b8f73e602de9b0ddccfebcb70652](https://github.com/hillbillydave/time_engine/tree/17d42ab6bdc7b8f73e602de9b0ddccfebcb70652). The notebook embeds the nine processed data rows, relevant original functions, archived result tables and source SHA-256 hashes. It runs without downloading anything. Reproduction begins with processed data; raw HEPData measurements and their experimental uncertainty model were not reconstructed.

The three accumulated observer times reproduce. The supplied code does **not** support the reported agreement of discrete and continuous geodesic lengths or exact invariance under the metric sweep. Several additional geometric and physical interpretations require assumptions beyond the equations given.

**Deliverables:** `equation_verification.ipynb` contains the executed derivations and tests; `verification_results.json` contains their numerical results and 84 passing audit assertions. Passing assertions mean the audit findings reproduce, not that all paper claims are true.

## Equations identified and checked

The paper's equations are unnumbered; E1–E9 are audit labels.

| Label | Location | Equation or construction | Finding |
|---|---|---|---|
| E1 | §2 p4; App A.1 p18 | \(X=(x,Q^2,\sigma,\kappa,\Pi,C)\) | Six features; only three independent inputs in the supplied map |
| E2 | §3 p5; App A.2 p19 | \(g^{(O)}=\operatorname{diag}(w_1,\ldots,w_6)\) | Valid positive metric if every weight is positive; code weights depend on coordinates |
| E3 | §4 p5; App A.3 p19 | \(T_O=\sum_k\sqrt{\Delta X_k^Tg^{(O)}(X_k)\Delta X_k}\) | Implemented faithfully as a finite-step, left-endpoint rule |
| E4 | §5.2 p7 | \(\theta_{exp}=\int\sigma\,ds\) | Code uses trapezoids with unit index steps |
| E5 | §6 pp7–8 | Metric angle between successive secants | Turning angle, not intrinsic Riemann curvature |
| E6 | §7 p8; App A.4 p19 | \(\kappa_t(k)=T_{k+1}-2T_k+T_{k-1}\) | Correct discrete second difference; derivative normalization and tensor interpretation do not follow |
| E7 | §10 p11; App B.5 p20 | \(|T_i-T_j|\ge\tfrac12\max_k|T_i-T_j|\) | Reproduces threshold labels; fails the identical-observer edge case without a guard |
| E8 | §11 p12 | Final pairwise time differences | Arithmetic reproduces within displayed rounding |
| E9 | App F p21 | \(g_{00}^{(O)}=-\Pi_O/E\) | Negative for positive capacity and energy; no spacetime derivation supplied |

The paper contains **no theorem/proof blocks or stepwise derivations**. Most equations are definitions. The notebook therefore verifies their consequences, reconstructs the code-only definitions, and supplies a nearby-case analytic extension rather than treating definitions as proven physical laws.

## Reproduced results

| Quantity | Recomputed |
|---|---:|
| Final O1 time | 74.0985520772 |
| Final O2 time | 12674.4435194555 |
| Final O3 time | 40071.8975709454 |
| O2 − O1 | 12600.3449673783 |
| O3 − O1 | 39997.7990188682 |
| O3 − O2 | 27397.4540514899 |
| Yield clock | 29.9890451686 |
| Experimental-style index clock | 1.6783 |
| Half-maximum horizon indices, every pair | 5, 6, 7, 8, zero-based |

No sign error was found in the displayed pairwise subtractions. The more consequential discrepancies are in the steps and interpretations below.

## Confirmed discrepancies

### D1 — Discrete and continuous lengths do not agree

**Location:** §9.2 p10; App B.4 p20. **Type:** computational steps/result. **Severity:** major. **Confidence:** high for the supplied implementation.

**Paper:** “the discrete and continuous geodesics agree.” App B.4 specifies “continuous geodesic via spline minimization”.

The actual `continuous_geodesic_length` function does not minimize a spline. It integrates a straight segment in the ambient feature coordinates, choosing each metric from the nearest data row in unscaled Euclidean coordinates. `build_graph` instead constructs a directed graph with index-neighbors, not nearest geometric neighbors.

| Supplied routine | Recomputed length |
|---|---:|
| Dijkstra, path [0, 2, 3, 5, 7, 8] | 6421.5782316105 |
| Straight-line integral, 500 samples | 2268.3888999446 |
| Straight-line integral, 5000 samples | 2268.3888492573 |

The first two differ by **64.68% of the graph length**, not by quadrature error. A missing V2 implementation might differ, but cannot substantiate agreement from the available archive.

**Fix:** replace the agreement claim with these routine-specific results, or supply the actual spline optimization, admissible manifold constraints and convergence evidence that support the claimed agreement.

### D2 — Exact metric-sweep invariance contradicts the implemented equation

**Location:** §12.2 pp13–14; App C.2 p20. **Type:** factors/sensitivity/archived outputs. **Severity:** major. **Confidence:** high.

**Paper:** “final times unchanged”.

For an O2 segment, write \(\ell=\sqrt{aA+bB+R}\), where \(A=(\Delta x)^2/(x^2+\epsilon)\). Then
\[
\frac{\partial T}{\partial a}=\sum_k\frac{A_k}{2\ell_k}>0
\]
when any x displacement is nonzero. SymPy verifies the derivative; the processed path has such displacements.

| O2 weights (a, b) | Recomputed final time |
|---|---:|
| (5, 2.5) | 12672.4798896738 |
| (10, 5) | 12673.1345129183 |
| (20, 10) | 12674.4435194555 |
| (40, 20) | 12677.0605735539 |
| (80, 40) | 12682.2908524766 |

The deterministic archive repeats the baseline for every setting. All 100 archived random-weight results are also identical; applying those same settings to the supplied metric gives times from **12672.5609954 to 12682.1159982**. The unavailable V2 code prevents diagnosing whether this is an ignored parameter, a reset or another implementation problem.

**Fix:** remove exact invariance and “metric-rigid” conclusions pending a corrected, executable sweep; report absolute and relative sensitivity separately.

### D3 — Noise injection freezes features that depend on yield

**Location:** §12.1 pp12–13; `stress_phase2.py: inject_noise_sigma`. **Type:** omitted propagation step. **Severity:** major. **Confidence:** high about the injection; V2 downstream behavior cannot be inspected.

**Paper:** “final observer times drifted only in the fifth to sixth decimal place”.

The injector perturbs sigma but leaves projection capacity and collapse unchanged, although the source defines both as proportional to sigma. The notebook compares frozen features against consistently rebuilt features using identical random multipliers: 200 runs, seed 20261117, Gaussian relative-noise standard deviations sampled from 0 to 10%.

| Observer | Maximum absolute change, frozen features | Maximum absolute change, rebuilt features |
|---|---:|---:|
| O1 | 0.0224141 | 2.0099849 |
| O2 | 0.0011008 | 8.0177463 |
| O3 | 0.0020499 | 25.3484851 |

These are new sensitivity runs, not a reproduction of the original random draws. Even the archived noise table has maximum absolute changes about **0.0232, 0.00109, 0.00148**, respectively, inconsistent with the quoted absolute-decimal-place description. Rebuilt-feature horizon **counts** remain four in these new runs; that narrower stability result survives. Gaussian 10% standard deviation is not a hard 10% bound.

**Fix:** rebuild every dependent feature after perturbation and state the noise distribution, seed and absolute/relative variation; distinguish this sensitivity experiment from propagation of experimental covariance.

### D4 — The supplied merge test merges one file

**Location:** §12.3 pp14–15; `stress_phase2.py: DATASET_CSVS`. **Type:** missing experimental step. **Severity:** major. **Confidence:** high.

**Paper:** “we take two datasets”.

The published configuration is `DATASET_CSVS = [BASE_CSV]`; the stored merged table has the original nine rows and identical numerical values. This tests a one-file pass-through. True concatenation of the ordered path with itself obeys
\[
T(P\Vert P)=2T(P)+d_L(P_{end},P_{start}),
\]
which the notebook verifies. O1 then reaches **3361.1837079**, not 74.0985521. Other merge conventions, including deduplication, produce different questions and must be specified.

**Fix:** replace the two-dataset claim with the actual one-file test, or provide a genuine two-input merge with documented ordering and duplicate handling.

### D5 — Finite-step time is direction-dependent

**Location:** E3; `compute_observer_time`. **Type:** discretization/limit. **Severity:** major for interpreting the sum as exact geometric length. **Confidence:** high.

Using the metric at the departing point makes a coarse step asymmetric. Reversing the same nine-row path changes O1 time from **74.0985521 to 699.0951873**. A Riemannian path length is reversal-invariant.

For the nearby one-dimensional case \(g=1/x^2\), the left estimates for 1→2 and 2→1 are 1 and 1/2, while the exact distance is \(\log2\). Refinement converges to the exact value. Integrating the *same original-coordinate piecewise-linear data path* continuously gives O1 length **54.6450427**; this is distinct from choosing new segmentwise geodesics.

**Fix:** call E3 a finite-step informational functional, or replace it with converged quadrature and report mesh error before interpreting it as path length.

### D6 — The MDS dissimilarity is not a verified distance metric

**Location:** §8 p9; `pairwise_distances_metric`. **Type:** symmetry/triangle inequality. **Severity:** major for geometric interpretation. **Confidence:** high.

The code evaluates the metric at the lower-index endpoint and copies the result into both matrix entries. Symmetry is imposed, but permuting the rows changes distances: reversing the row order changes one pair by up to **2.0851538**. The constructed matrix also violates a triangle inequality by **2.0653935**. Its classical-MDS Gram matrix has negative eigenvalues well beyond numerical roundoff. These are diagnostics, not a rerun of stochastic MDS.

**Fix:** use symmetric, order-independent distances from a defined geometry; report embedding distortion and do not infer physical surface curvature from the plotted shape alone.

## Factors, limits and assumptions requiring correction or qualification

### D7 — Second difference is not a tensor or normalized second derivative

**Location:** §7 p8; App A.4 p19. **Type:** missing factor/transformation rule. **Severity:** major for the tensor claim. **Confidence:** high.

E6 is exactly \(\ell_k-\ell_{k-1}\), which may be positive or negative. On a uniform grid,
\[
T(s+h)-2T(s)+T(s-h)=h^2T''(s)+\frac{h^4}{12}T^{(4)}(s)+O(h^6).
\]
A second-derivative estimate needs division by \(h^2\). On unequal steps it needs the nonuniform formula given and tested in notebook §5. Further, \(T(s)=s\) has zero second derivative, while the reparameterization \(s=u^2\) gives second derivative 2. No tensor transformation law is established.

**Fix:** rename it the “index-based second time difference”; introduce grid factors and a connection if a covariant Hessian is intended.

### D8 — The experimental-style clock uses an unspecified measure

**Location:** §5.2 p7; clock loop. **Type:** omitted measure/calibration. **Severity:** major for physical clock interpretation. **Confidence:** high.

The trapezoidal factor 1/2 is correct. The code sets \(\Delta s=1\), rather than computing geometric arclength, exposure or physical bin widths. Subdividing a constant-yield path doubles this clock if unit steps are retained; correct physical step sizes leave the integral unchanged. The input sigma is a differential cross-section, not an event count or time in seconds.

**Fix:** define ds and its units, include the appropriate quadrature weights, and provide exposure/bin integration and time calibration where physical interpretations require them.

### D9 — Half-maximum threshold does not prove a causal horizon

**Location:** §10 p11; App B.5 p20. **Type:** limiting case/missing inference. **Severity:** major for causality. **Confidence:** high.

Identical observers satisfy \(0\ge0\), so the printed threshold labels every row as a horizon. For proportional metrics, \(g_2=cg_1\), times satisfy \(T_2=\sqrt cT_1\): a constant calibration reconciles them exactly, yet the threshold still flags the latter half of accumulated length. A future endpoint can also change an earlier label because the maximum is retrospective.

**Fix:** add a zero-divergence guard and describe a retrospective disagreement threshold. A causal interpretation requires additional causal structure and cannot follow from this threshold alone.

### D10 — Six coordinates do not establish six independent dimensions

**Location:** §2 p4; App A.1 p18; source preprocessing. **Type:** rank/omitted constraint. **Severity:** major for manifold dimension. **Confidence:** high for the supplied map.

The code defines \(\kappa,\Pi,C\) from \((x,q,\sigma)\), with \(C=\Pi/10^5\) exactly. The embedding Jacobian has rank three: its first three rows form the identity. The appropriate induced metric is \(G=J^TgJ\), not an unconstrained six-dimensional interpretation. SymPy verifies the rank and symmetry; all sampled induced metrics have positive eigenvalues.

**Fix:** distinguish a six-feature ambient representation from a three-input derived surface, and specify whether any proposed geodesic is constrained to that surface.

### D11 — Turning angles are not intrinsic curvature; zero tangents are mishandled

**Location:** §6 pp7–8; `local_curvature`. **Type:** definition/degenerate limit. **Severity:** major for intrinsic-curvature interpretation; minor implementation edge case. **Confidence:** high.

The routine returns an angle in radians between successive secants. A circle in a flat Euclidean ambient metric has nonzero turning angles despite zero ambient Riemann curvature. For repeated points, the source's tiny denominator guards return **π/2**, although the angle is undefined. Endpoint zeros are padding conventions.

**Fix:** label the output a metric turning angle; return missing values for zero-length tangents. Specify arclength normalization or an intrinsic curvature calculation when those quantities are intended.

### D12 — Metric normalization and regularization control the result

**Location:** E2–E3; App B.1 p19; source metrics. **Type:** scale factors/limits/units. **Severity:** major for cross-observer physical comparisons. **Confidence:** high.

Uniform scaling gives **\(T[cg]=\sqrt c\,T[g]\)**, not invariance. For O2, multiplying the entire metric by 16 changes final time from 12674.4435195 to **50697.7740778**. The source's normalization rescales output series for plotting, not input features before E3. The raw derived-curvature coordinate contributes **99.85% of the sum of squared segment lengths under O2**; the O3/O2 time ratio is about **3.16163**, close to the square root of their 10:1 constant curvature weights.

For \(g=a/(X^2+\epsilon)\), changing coordinate units to \(Y=sX\) requires \(\epsilon_Y=s^2\epsilon_X\), along with the metric transformation. Reusing 1e−12 under arbitrary unit changes is not exactly covariant. Positive-to-positive distances have a finite logarithmic limit as epsilon→0; distances from zero to a positive point diverge. SymPy verifies both limits.

**Fix:** specify units, reference scales and regulator transformations; calibrate metric scale before assigning physical meaning to time ratios. State the positivity assumptions: the yield-clock matrix is only semidefinite on the full space.

### D13 — Fisher and spacetime claims lack derivation in this paper

**Location:** §3 p5; App F p21. **Type:** omitted probabilistic model/signature/derivation. **Severity:** major if interpreted as established physics. **Confidence:** high about the scope of the supplied text.

“Fisher-type” weights do not specify a likelihood or show that they equal the Fisher information of CMS measurements. A mathematical likelihood realization is possible, as the extension below explains, but it is not a demonstrated experimental model.

For App F, the minus sign in \(g_{00}=-\Pi/E\) is internally consistent with a negative time-time component when capacity and energy are positive. It is **not** an entry that can simply be inserted into the positive-definite observer metric. Under an additional static spacetime ansatz, identifying \(N^2=\Pi/E\) would give \(d\tau=\sqrt{\Pi/E}\,dt\), with a square-root factor. The paper supplies neither that ansatz nor a derivation of the listed capacity identity, Kerr conditions or redshift relations. A vanishing lapse component alone does not establish a regular horizon.

**Fix:** present these as conditional extensions until a likelihood and a separately defined spacetime metric, field equations and boundary conditions are supplied.

## Nearby-case extension and proof status

**No proof assistant certification is claimed.** Lean, Lake and Coq executables were checked and were unavailable. There is no theorem/proof block in the source paper to translate directly. Instead, notebook §3 proves an extension analytically and checks its algebra and geodesic equation in SymPy.

For any positive separable product metric
\[
g=\operatorname{diag}(g_i(X_i)),\qquad z_i=\int^{X_i}\sqrt{g_i(u)}\,du,
\]
one has \(ds^2=\sum_i dz_i^2\). On a product of coordinate intervals, the transformed domain is rectangular; a straight z path minimizes length. Thus all three implemented ambient observer metrics are intrinsically flat, although a constrained derived surface can have nonzero induced curvature.

For their inverse-square-regularized entries,
\[
z_i=\sqrt{a_i}\operatorname{asinh}(X_i/\sqrt\epsilon),\qquad
X_i=\sqrt\epsilon\sinh(z_i/\sqrt{a_i}).
\]
Constant weights instead give linear transformations. SymPy checks the isometry, the Christoffel sign and factor \(\Gamma=-X/(X^2+\epsilon)\), and the resulting geodesic ODE. Independent numerical quadrature verifies the O2 exact ambient endpoint distance **2268.38406295**.

For O1, the exact ambient endpoint distance is **19.0501005**; the sum of shortest ambient distances between consecutive rows is **51.9249493**; continuous integration of the original-coordinate piecewise-linear path is **54.6450427**; the paper's left-endpoint sum is **74.0985521**. These are different constructions, not interchangeable corrected values. Ambient geodesics generally leave the derived surface, so they provide lower bounds rather than certified surface geodesics.

A nearby statistical construction is also available: choose \(Y\mid X\sim N(z(X),I)\). Its Fisher metric is \(J_z^TJ_z=g\). This demonstrates a possible likelihood realization, **not** that the paper has derived a CMS likelihood.

## Remaining verification boundary

The notebook verifies the accessible equations and their mathematical consequences. It does not establish time in seconds, causal horizons, intrinsic curvature of the constrained surface, Kerr geometry or experimental uncertainty propagation. The missing V2 implementation prevents full original stress-suite reproduction or attribution of the constant-weight-sweep outputs to a particular bug. The exact ambient extension supplies an independent diagnostic, not a replacement physical theory.
