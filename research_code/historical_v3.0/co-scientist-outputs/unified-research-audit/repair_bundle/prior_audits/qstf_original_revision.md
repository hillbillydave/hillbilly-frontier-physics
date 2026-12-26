# Residual-Weighted Duration in Pulsar Timing Arrays
## A corrected working specification of the Quiet Scalar Time Framework

**David E. Blackwell**  
Hillbilly Storm Chasers Research Division  
ORCID: 0009-0001-8447-9113

**Editorial status — 17 November 2026:** Proposed replacement technical draft for QSTF v2.0, not an author-approved new release. The original PDF is unchanged. Mathematical definitions and interpretations are corrected below. The observational analysis has **not** been rerun: data-dependent conclusions are withheld rather than replaced with invented results. Numerical implementation choices identified as pending must be resolved before this becomes a completed empirical paper.

> The quiet between pulses can be measured. What that quiet means must be tested.

## Abstract

The Quiet Scalar Time Framework (QSTF) defines a duration statistic from the smoothed magnitude of pulsar timing residuals. A positive, dimensionless weight is integrated over an observation interval to obtain a residual-weighted duration. This construction makes the statistic sensitive to observational noise, processing choices, and reference calibration by definition. It does not, without an independent measurement model, establish a change in physical proper time. This corrected specification distinguishes the residual-weighted duration from relativistic proper time, corrects the centered smoothing kernel, and defines the unamplified baseline consistently. The three plotted quantities—duration ratio, residual-weighted duration, and observation span—obey an exact algebraic constraint and therefore describe a two-dimensional surface in a three-axis feature space. Previous claims concerning metric curvature, dynamical fixed points, and a distinct orphan-pulse species are not retained as established results. Their assessment requires a reproducible catalog, source-level verification, and comparisons with noise-only analyses. QSTF is presented here as an exploratory diagnostic whose observational value remains to be tested.

## 1. Introduction

A pulsar is heard through an instrument, a propagation path, and a timing model. QSTF begins with a question about that listening: can a statistic constructed from residual magnitudes help describe how observational subsets differ?

The distinction between a statistic and a physical clock is essential. A quantity with units of time is not identified with proper time solely because it is an integral. Likewise, a difference between processing pipelines is not, by itself, evidence that the measurement process changes the source's physical elapsed time. This draft retains QSTF's interest in the quiet between pulses while limiting its claims to what its definitions support.

The earlier manuscript described backend fingerprints, pulsar families, and an isolated candidate called the orphan pulse. Those descriptions are treated here as hypotheses requiring reconstruction from the original records. This revision supplies a consistent mathematical specification and identifies the evidence needed to evaluate them.

## 2. Mathematical definition

### 2.1. Residuals and observation intervals

Let R_i be the timing residual at observation time t_i, expressed in seconds. Residuals must come from a declared timing solution and processing configuration. Write schematically

\[
R_i=\operatorname{TOA}(t_i)-\operatorname{Model}(t_i),\qquad A_i=|R_i|.
\]

The schematic subtraction is not a substitute for documenting the actual timing software, model parameters, reference ephemeris, time scale, and fit procedure.

An observation group contains an explicitly specified set of records with ordered times. Its coordinate span is

\[
s=t_{\mathrm{end}}-t_{\mathrm{start}}>0.
\]

A group is not interchangeable with a single TOA, an observing session, a backend's entire record, or a per-pulsar aggregate. The grouping rule must be fixed before comparisons. A zero-span group cannot supply a duration ratio and is excluded with a recorded reason.

### 2.2. The quiet statistic and corrected centered kernel

For a complete, uniformly indexed window with integer k ≥ 1, define

\[
S_i=\sum_{j=-k}^{k} W_j A_{i+j},
\qquad
W_j=\frac{1+\cos(\pi j/k)}{\sum_{\ell=-k}^{k}[1+\cos(\pi\ell/k)]}.
\]

The weights are nonnegative, sum to one, and have their maximum at the central sample. S has units of seconds. The term *quiet statistic* is a descriptive name for this smoothed residual magnitude; it is not a separately measured physical field.

The plus sign corrects the centered Hann taper intended in the earlier manuscript. Its printed minus-sign formula suppresses the center and emphasizes the endpoints. The earlier appendix also gave a uniform moving average. These formulas are not interchangeable, and the actual historical implementation remains to be checked.

Index-based smoothing does not guarantee a fixed physical smoothing duration for irregularly sampled data. Before application, the implementation must specify whether it uses index-based windows, time-distance weights, or an explicitly resampled series. It must also report edge treatment, window width, gap handling, and any outlier clipping. No numerical choice is inferred here from the previous paper.

### 2.3. Positive denominators and regularization

The original inverse-residual statistic is defined only where S > 0. If zeros or sufficiently small values occur, an analysis must either flag the affected group as undefined or use a declared regularization.

One possible regularized version is

\[
S_\epsilon(t)=\max[S(t),\epsilon],\qquad \epsilon>0.
\]

This is a **proposed numerical safeguard**, not a claim about what the original analysis used. If adopted, its value, units, and sensitivity tests must be reported. Both appearances of S in the weight below use S_ε for this proposed version. A floor can limit numerical divergence while introducing its own dependence; it cannot be hidden as a harmless implementation detail.

In what follows, S_* denotes either an explicitly positive unregularized S or the disclosed regularized S_ε.

### 2.4. Added boost and the unamplified baseline

Define

\[
B(S_*)=1+\frac{a}{1+\exp[(S_*-S_q)/w]},
\qquad a\ge0,\quad w>0.
\]

S_q and w have the same time units as S_*. The parameter a is dimensionless and is related to the earlier notation by

\[
a=\mathrm{BOOST\_FACTOR}-1.
\]

The **unamplified baseline** is a = 0, so B = 1. In the earlier notation this is BOOST_FACTOR = 1, not zero. Large positive values of (S_* − S_q)/w give B approaching 1; large negative values give B approaching 1 + a.

This factor enhances small-S contributions relative to the baseline. It does not make the underlying residuals noise-free.

### 2.5. Residual-weighted duration

Let S_ref > 0 be a fixed, declared reference residual magnitude, in seconds. Define

\[
f_Q(t)=\frac{S_{\mathrm{ref}}}{S_*(t)}B[S_*(t)],
\]

\[
T_Q=\int_{t_{\mathrm{start}}}^{t_{\mathrm{end}}}f_Q(t)\,dt,
\qquad r_Q=\frac{T_Q}{s}.
\]

The weight f_Q and ratio r_Q are dimensionless; T_Q and s have units of time. T_Q replaces the earlier use of τ to avoid implying that this constructed statistic has been established as physical proper time.

A reproducible calculation must specify interpolation and quadrature, including how observation gaps contribute. Integrating across a gap requires an interpolation assumption; excluding it changes the integration support. Either policy must be disclosed along with whether the denominator remains the full coordinate span or is replaced by a separately defined coverage duration. This draft retains s as the full coordinate span and does not silently substitute another denominator.

### 2.6. Direction of dependence and reference calibration

For the unregularized positive-S case,

\[
\frac{d f_Q}{dS}=\frac{S_{\mathrm{ref}}}{S^2}\,[S B'(S)-B(S)]<0,
\]

because B > 0 and B′ ≤ 0 for the permitted parameters. At fixed reference and boost parameters, smaller smoothed residual magnitudes give larger weights. For the proposed hard-floor version the weight is constant below the floor and decreases above it.

The earlier statement that noise stretches time while clarity compresses it is therefore not retained. A ranking among heterogeneous datasets cannot be explained by reversing this derivative; it requires examining their actual distributions and analysis settings.

Changing S_ref alone by a constant factor changes T_Q and r_Q by that same factor. A shared reference calibration must therefore be fixed for comparisons. Even at a = 0,

\[
f_Q=S_{\mathrm{ref}}/S_*,
\]

so residual dependence remains. The baseline is not a noise-removal experiment.

### 2.7. Accumulated residual magnitude

If useful as a separate summary, define

\[
A_Q(t)=\int_{t_0}^{t} S(u)\,du.
\]

A_Q has units of time squared, and dA_Q/dt = S has units of time. These definitions replace the earlier labels “phase” and “decoherence rate”; no dimensionless phase or inverse-time physical rate is established by these equations.

## 3. Feature-space representation

### 3.1. Three plotted coordinates, two degrees of freedom

A group may be displayed as

\[
\mathbf{T}=(r_Q,T_Q,s),\qquad T_Q=r_Qs.
\]

This is a three-axis visualization with an exact constraint. For s > 0, individual records lie on a two-dimensional surface in the ambient plotting space. The coordinates do not establish three independent temporal dimensions.

The identity supplies a record-level integrity check. It must be evaluated using consistent time units and unrounded values. Separately averaged coordinates need not obey the identity, so centroids must be labeled as aggregates rather than presented as individual observations.

### 3.2. Distances and scaling

Unscaled Euclidean distance between a dimensionless ratio and time-valued coordinates depends on the chosen units. Any distance-based analysis must declare a dimensionless feature transform and its fitted scales. These choices must be fixed before evaluating a held-out candidate.

A nonredundant analysis can use r_Q and s with declared scaling. A three-axis display may still show T_Q, but including all three in clustering is a modeling choice that gives the derived coordinate additional influence. It is not three independent sources of evidence. No specific scaling or clustering outcome is asserted in this draft.

### 3.3. Metric curvature and density structure

A constant positive diagonal ambient metric has zero Riemann curvature. Its determinant is a constant metric quantity, not a local curvature diagnostic. Accordingly, the earlier definition of temporal curvature as det(g) is removed.

If a density estimate D is fitted in specified standardized coordinates, its Hessian can describe local density morphology in those coordinates. It is not identified here with the metric's curvature tensor. Such an analysis would need an estimator, bandwidth selection, and sensitivity assessment; none is reported as completed.

### 3.4. Sensitivity is not dynamical stability

Changes under continuous processing parameters can be described using finite perturbations on declared dimensionless scales. Backend categories require explicit between-category comparisons rather than an undefined derivative with respect to a label.

No dynamical flow is specified here. Therefore no equilibrium, geodesic interpretation, non-hyperbolic fixed point, or dynamical stability classification is assigned to a pulsar or outlier. Principal-component axes, if computed on declared features, would be statistical directions rather than independent physical time directions.

## 4. Observational analysis: reconstruction requirements

The earlier manuscript names NANOGrav 15-year narrowband and wideband products and EPTA observations. The exact source manifest, EPTA release, selections, and analysis configuration remain to be recovered. This draft does not claim that the full datasets have been reprocessed.

A reconstructed analysis must document:

- **Input provenance** — release identifiers, pulsar names, timing and parameter files, file checksums, software versions, and timing configuration.
- **Observation groups** — membership, backend/receiver flags, time limits and time scale, number of TOAs, and gap/coverage information.
- **Numerical configuration** — residual units, clipping policy, smoothing definition and width, interpolation and integration, positive-denominator policy, S_ref, S_q, w, and a.
- **Feature analysis** — transformation, scaling, group-to-pulsar aggregation, clustering configuration and random seed, and anomaly rule.

For backend comparisons, overlapping pulsars and comparable epochs should be analyzed separately from unmatched population summaries. Removing a backend identifies which observations support a feature, not whether the feature is astrophysical. Sample-count-matched removal comparisons are needed before attributing special significance to a backend's removal.

Noise-only simulations and the observed records should pass through the same pipeline to determine whether the proposed signatures require an additional explanation. The noise model and its fitted uncertainty must be supplied; this draft does not claim that such a null experiment has been performed.

## 5. Results and current evidential status

### 5.1. Results established by the definitions

The corrected specification establishes the following mathematical properties, not new observational findings:

1. T_Q is a duration-valued functional of the residual processing and reference calibration.
2. Its local weight decreases with positive S under fixed parameters, except for a flat segment if the proposed floor is used.
3. Removing added boost leaves inverse-residual weighting in place.
4. The three plotted coordinates satisfy T_Q = r_Qs for each original observation group.
5. A constant diagonal ambient metric does not supply nonzero metric curvature.

### 5.2. Observational conclusions withheld pending reconstruction

The previous descriptions of a narrowband river, wideband ridge, EPTA island, and four temporal families are not treated as verified results in this revision. Their recovery requires the computed catalog and numerical analysis products. Neither four K-means labels nor distance from a centroid establishes a new physical species.

The same limit applies to the reported 100–1300 ratios and their attribution to particular backend behavior. They are historical claims from the previous draft, not recalculated measurements reported here.

## 6. The orphan candidate

The earlier manuscript reports r = 2.732, τ = 1.4256, and span = 0.651, without sufficient unit or source information to reconcile them. If the two time values are in the same units,

\[
1.4256/0.651=2.189861751\ldots\ne2.732.
\]

There is no justified way to select a corrected coordinate from the PDF alone. None of these values is adopted as the candidate's verified position in this revision.

The reported interval MJD 56312.4–56312.9 has a numerical width of 0.5 day. Interpreted on a UTC MJD scale, it corresponds to **20 January 2013, 09:36–21:36 UTC**, not 14 July 2013. This corrects the calendar arithmetic; the original timing-file time scale and the interval's association with a particular source still require verification.

The candidate therefore remains unresolved. A reproducible identification requires the pulsar, release and file names, selected TOA records, time scale, backend flags, grouping rule, processing parameters, and corrected coordinate triple. Its anomaly assessment must use a predeclared metric and rule. The previous claims of a fifth species, unique Jacobian signature, and non-hyperbolic fixed point are removed.

## 7. Discussion

The useful question is whether QSTF adds a reproducible diagnostic of residual structure beyond what its inputs and processing choices already imply. It is not enough that the statistic changes when the inputs change: this dependence is built into its definition.

Matched observations and full-pipeline null tests can examine whether reported differences are explained by sampling, residual distributions, calibration, or instrument selection. An outlier's status must survive reasonable changes in smoothing and regularization, rather than depend on one undocumented choice.

A physical proper-time interpretation remains a separate hypothesis. It would require a measurement model connecting QSTF to an independently measured observable and a test that distinguishes the proposed effect from ordinary processing and noise. No such validation is claimed here.

The quiet remains the subject of the framework. Its meaning must follow the evidence, rather than be supplied by the names given to a plot.

## 8. Conclusion

QSTF can be specified consistently as a residual-weighted duration statistic. This revision corrects its centered smoothing kernel, baseline boost convention, dimensional interpretation, and feature-space geometry. It does not claim that physical proper time has changed or that the orphan candidate is a new temporal species.

The next step is source-level reconstruction and reanalysis. Until then, the corrected mathematics is available, while the empirical rankings, taxonomy, and candidate interpretation remain unresolved.

## Data and code availability

The revision was prepared from the QSTF v2.0 PDF. No underlying TOA files, parameter files, fitted residuals, executable QSTF implementation, or computed catalog were supplied for this correction. A reproducible release must provide the inputs or their public identifiers and exact selection instructions, versioned code, full settings, and machine-readable outputs.

## References retained from the original manuscript

**Editorial note:** The entries below retain the original bibliographic wording, including annotations. They have not been independently verified or corrected in this revision. Their presence does not establish support for QSTF's removed physical or geometric claims. This draft is not submission-ready until reference metadata and their use are checked.

[1] NANOGrav Collaboration (2023). The NANOGrav 15-Year Data Set: Evidence for a Gravitational-Wave Background. Astrophysical Journal Letters, 951, L1.

[2] EPTA Collaboration (2023). The European Pulsar Timing Array: First Evidence for a Nanohertz Gravitational-Wave Background. Astronomy & Astrophysics, 678, A48.

[3] Kletetschka, G. (2025). Three-Dimensional Time: A Mathematical Framework for Fundamental Physics. World Scientific Publishing.

[4] Shannon, C. E. (1948). A Mathematical Theory of Communication. Bell System Technical Journal, 27, 379–423.

[5] Umegaki, H. (1962). Conditional Expectation in an Operator Algebra. Kodai Mathematical Seminar Reports, 14, 59–85. (Foundational work on quantum relative entropy.)

[6] Petz, D. (2001). Entropy, von Neumann and the von Neumann Entropy. In Quantum Probability Communications, World Scientific. (Modern treatment of modular operators and relative entropy.)

[7] Sorkin, R. D. (1994). Quantum Measure Theory and Its Interpretation. In Quantum Classical Correspondence, 229–251. (Conceptual groundwork for emergent time and informational frameworks.)

[8] Cover, T. M., & Thomas, J. A. (2006). Elements of Information Theory. Wiley-Interscience. (Standard reference for entropy, divergence, and information geometry.)

[9] Bekenstein, J. D. (1973). Black Holes and Entropy. Physical Review D, 7, 2333–2346. (Foundational link between entropy and geometry.)

[10] Verlinde, E. (2011). On the Origin of Gravity and the Laws of Newton. Journal of High Energy Physics, 2011, 29. (Representative of emergent-gravity perspectives relevant to QSTF.)

[11] Strogatz, S. H. (2018). Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering. CRC Press. (Background for manifold structure, clustering behavior, and dynamical interpretation.)
