# v4.6 — Conservation, local sensitivity, overdamped reduction and sampling nulls

**Author and Framework Developer: David E. Blackwell**  
ORCID: 0009-0001-8447-9113  
**Edition:** 20 November 2026.

## Completed integration

The full **179-page** monograph incorporates the approved corrections while preserving v4.5. It contains seven parts, 25 chapters, 15 appendices and 275 scoped sections. PDF, editable Word, Markdown master and standalone LaTeX are supplied. No full research/code ZIP was created.

| Location | Adopted correction | Scope/status |
|---|---|---|
| §1.2.1 | Theorem-status convention and current item table | PROVEN, ESTABLISHED, CONDITIONAL, CONJECTURAL, OPEN and the separate empirical administrative label are distinguished. |
| §12.15 | T4F-L4 segment-integral proof | PROVEN local sensitivity inequality on a compact convex nondegenerate C1 domain; physical robustness is not demonstrated. |
| §13.2 | Ordinary action versus supplied damping | The ordinary oscillator action does not produce the damping term; no microscopic elimination is claimed. |
| §14.3 | T5-OD Conditional Overdamped Reduction Theorem | Explicit position and derivative bounds from an assumed dissipative equation, including initial-layer and data restrictions. |
| §15.3 | T6A-METRIC candidate metric closure | CONJECTURAL stress ansatz, with a proved divergence identity and explicit conservation/total-exchange obligations. |
| §23.1 | Population variance null and random variance-ratio statistic | Exact Gaussian benchmark laws with estimator divisors; no actual timing-pipeline calibration, registration or test. |

## 1. Naming and status conventions

**T6A-L1 remains the existing conditional finite-dimensional ODE theorem.** The metric proposal is named **T6A-METRIC**, avoiding a collision between a proved conditional finite-model statement and a conjectural physical ansatz.

Upper-case **ESTABLISHED** is restricted to a specified reproduced finite computational claim, with input/software/tolerance/coverage limits. It is not a general theorem or physical confirmation. **PROVEN** retains all mathematical hypotheses. A result can be mathematically proved yet conditional in physical application.

The new badges supplement rather than replace the eight evidentiary roles, six frontier-register classifications or seven-field scope contracts. The main frontier table's mathematical T1/T2/T3 cells now read PROVEN rather than using “Established” as a potentially ambiguous badge.

## 2. Metric closure and conservation

The candidate now uses one constant normalization A for both kinetic stress terms and includes −gV. The divergence is explicitly derived as (A□F−V′)∇F. Conservation must follow from compatible dynamics or accounted matter/informational exchange; it is not supplied by covariance or the entropy identity.

The text retains all dependent-state/reference/metric variation obligations. It also specifies the physical normalization requirement for dimensionless entropy, the extra terms needed for varying A, and the distinction between a composite entropy field and an independently varied scalar. The exact entropy split does not bound gradient-stress error without derivative control.

The zero-field limit removes only this candidate contribution when gradients vanish and V(0)=0. A full GR limit must account for other reference/bath/constraint stress; small field values alone do not control gradients. Einstein curvature and Newton's constant remain inserted inputs.

## 3. Local bound versus physical robustness

T4F-L4 now uses the exact integral of the Fréchet derivative along a segment, not an unjustified quadratic Taylor remainder. The common compact convex regular chart, consistent Gibbs reference, fixed source and positive variance floors are explicit.

The theorem yields R_K≤L_K diam(K_adm), with a moment-derivative bound for L_K. It does not demonstrate R_K<ε for a physically justified reference class. A bound can be finite yet uninformative; failure of a sufficient bound is not proof that the actual score variation exceeds a tolerance. Universality remains open.

## 4. Conditional overdamped reduction

The new theorem starts from the supplied damped oscillator, with positive constant mass, friction and stiffness, a C1 source, equal initial positions and controlled initial velocity. Its Green-function proof gives explicit finite-time position and derivative-error bounds.

The position estimate is O(ε) for uniformly controlled rescaled data. The derivative estimate contains a fast initial layer. The first-order law applies after that layer or from the start for appropriately well-prepared initial data. A diverging initial velocity supplies a concrete counterexample to a timescale-ratio-only position claim.

This result does not derive damping, identify the informational coordinate, eliminate bath noise or prove action emergence. The earlier exact finite Gaussian influence-action component remains preserved within its own model.

## 5. Population null and sampling distribution

The population null is equality of held/training population variances. The observed ratio remains random. For independent iid Gaussian blocks, unbiased sample-variance ratios follow an F law; the active divisor-equals-block-length convention instead gives a scaled F law.

For the retained 80/40 mock sizes, the divisor-n ratio mean is **78/77**, whereas the unbiased-ratio mean is **79/77**, neither exactly one. The distributional identities are marginal over both blocks; conditional forecast calibration is a separate problem.

Autocorrelation, fitting, common noise, heterogeneous uncertainties and cross-block dependence prevent automatic substitution of the iid law. Actual pipeline calibration, the predictive bridge, thresholds, eligibility and external registration remain unresolved.

**No endpoint drift:** Chapter 22's future-block variance in seconds squared, quadratic primary score, gated rank/replication rule and required-unset fields are unchanged. Q_V denotes only the already permitted dimensionless descriptive normalization.

## 6. Verification and preservation

- **41 new synthetic/component checks pass**, covering the sensitivity integral, stress divergence, conservation counterexamples, overdamped bounds/initial layers and Gaussian/scaled-F sampling benchmarks.
- Retained suites rerun successfully: **32 theorem**, **24 source-map**, **61 reconciliation**, **22 restoration/component** and **38 reference/coupling** checks. These counts are not independent physical results.
- All **357** v4.5 display blocks remain verbatim and in order; v4.6 has **373** displays.
- All **32** legacy numbered equations, prior scope contracts and bibliography entries remain unchanged.
- **All of Chapter 22 and Appendix O are byte-identical** to v4.5; the standalone draft template is also unchanged.
- All **275** sections pass the seven-field contract check.
- All **99** previous frontier-register rows are preserved, with five added scoped entries. The **104** rows comprise 17 Proven Theorem, 7 Conditional Theorem, 22 Tracked Assumption, 7 Robustness Program, 31 Open Theorem Program and 20 Falsification Program records. Umbrella/component records are not counts of independent discoveries.
- Word schema validation passes with **904 native mathematical objects**, including 373 displays.
- Standalone LaTeX parses, but **was not compiled**. The PDF was generated independently with static mathematical SVG. No full page-by-page visual certification is claimed.

The numerical diagnostic tolerances are fixture/software checks, not selected scientific decision thresholds. No reserved measurements, held-out outcomes, declarations, physical predictions, registrations or empirical replication were produced or accessed.

## Historical accuracy

v4.5 already left the parent T5 programs open and already recorded the divisor-n mock expectation 78/77 in Appendix N. The unqualified E(Q)=1 and action-completion language appeared in the proposed additions, not as those validated v4.5 results. v4.6 supplies the requested explicit theorems/conventions and prevents those proposed overstatements from entering the master; it does not invent an earlier error or erase valid scoped components.

**v4.6 Markdown SHA-256:** `66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2`.
