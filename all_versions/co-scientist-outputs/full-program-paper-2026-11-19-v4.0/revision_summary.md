# v4.0 reconstruction — change and verification summary

**Author and Framework Developer: David E. Blackwell**  
**19 November 2026**

This is a major manuscript reconstruction, not a relabeling of v3.2. **No full ZIP was created.** Earlier versions remain intact; the latest full research-code archive is still the separately preserved v3.0 package.

## One theorem-development argument

The monograph now has **seven parts, 25 main chapters and 11 supporting appendices**:

| Part | Main chapters | Function |
|---|---|---|
| I. The Hillbilly Frontier Physics Framework | 1–3 | Declaration, authorship, evidentiary roles, operational geometry and reference construction |
| II. The Theorem Ladder | 4–7 | T1 response detectability, T2 controlled reduction, T3A–T3E and the canonical responsive reset realization |
| III. Source Selection Program | 8–12 | T4A/T4B, exact stability and thresholds, and T4E.1–T4E.3 matter-to-source mapping |
| IV. Emergence Program | 13–14 | T5A action existence and T5B memory elimination |
| V. State–Metric Coupling | 15–17 | T6A joint constrained variation, T6B constraint propagation and T6C reference dynamics |
| VI. Information-to-Gravity Matching | 18–20 | T7A coupling structure, T7B Einstein limit and T7C observable deviations |
| VII. Empirical Validation | 21–25 | T8A–T8D gates, Frontier Table, results not established and final scientific position |

The main text follows mathematical construction, proof, benchmark realization, obstruction and the next missing bridge. Detailed verification and exploratory application records no longer organize the main argument.

Appendices A–D retain the thermal, transverse, conditional gravity and short algebraic calculations. The fixed-rate negative control is now Appendix E; QSTF is F; radial consistency is G; exploratory applications and failed extrapolations are H; cohort access/eligibility is I; reproducibility is J; gravity-bridge distinctions are K. The existing bibliography and source-specific credits remain unchanged.

## Mathematical corrections required by the master outline

**T1:** A nonzero generator derivative does not guarantee response for every fixed preparation or selected observable. The revised theorem proves existence of a full-rank preparation and Hermitian observable with nonzero short-time response for a specified differentiable finite-dimensional CPTP semigroup. Its proof uses Duhamel differentiation and a positive leading coefficient. A source-blind maximally mixed preparation supplies the counterexample to an unrestricted reading. This is not a derivation of the physical matter coupling.

**T2:** The forced contraction bound retains the factor `(1-exp(-Gamma*t))/Gamma`. The vector extension requires a uniform propagator estimate, not a bare spectral-gap assertion. A nonnormal matrix example demonstrates the missing transient-control issue. Relative entropy dominance, invariant graphs and reduced actions remain separate claims.

**T3:** The five proved stages are now T3A–T3E, corresponding to the earlier T3.1–T3.5. Both directions of the exact closure criterion remain proved. T3.6 domain characterization is retained as an open program; the existing finite weak-source certificate and its coherent/sign-changing obstructions are not erased or enlarged by assertion.

**T4:** The entropy-ratio equality remains an exact statement about the commuting **weak-static-source limit**, not arbitrary finite sources or histories. Exact threshold fractions are retained. T4E.2 now explicitly contains the maximum-alignment theorem: unit variance and centering fix the signed optimizer, arbitrary identity shifts remain without centering, and squared alignment has both signs. A unique literal unnormalized `M proportional to K` is not asserted. Optimization remains distinct from physical source emergence.

**T5–T8:** These remain open proof/testing programs. Memory-kernel localization and reference evolution are stated as physical targets, not completed derivations. T6 treats sigma and K as constrained by the normalized-exponential relation; its moving-coordinate formula is component kinematics, not closed joint dynamics. T8 remains a sequence of empirical gates, not mathematical proof of a physical theory.

## Scientific record and verification

- **32 new named synthetic/structural checks pass**, including T1 response quantifiers, the inverse-rate bound, nonnormal transients, covariance geometry, optimizer freedoms and a moving-reference finite difference. These are not observations, physical source derivations or reruns of the ten historical component commands.
- All **32 inherited numbered equations**, including their mathematical content and numbering, are preserved. The technical Appendix A–D display mathematics and deferred empirical-protocol text are preserved; explicit chapter/appendix references resolve.
- The reading PDF has **85 pages**. Word contains **545 native editable math objects**: 244 display and 301 inline. Schema validation passes with no Pandoc math-conversion warnings. A matrix-property ordering defect in Pandoc's OOXML output is corrected without changing the matrices or mathematical text.
- The standalone LaTeX structurally parses with the same math counts. **It was not compiler-tested.** The PDF was produced through semantic HTML, static MathJax SVG and WeasyPrint. No full page-by-page visual certification is claimed.
- Reserved measurement bodies remain excluded, investigator declarations remain unsigned, and no new retrieval, unblinding, forecast or observational claim was performed.

The central frontier is the physically justified chain **stress/matter sector → source operator → informational observable**, with the source, reference and bath law specified independently of the desired alignment.

## Working sources

`full_paper.md` is the complete assembled manuscript. Authored reconstruction sources are in `sections/`, led by `monograph_core.md`. `scripts/assemble_monograph.py` combines them with the frozen v3.2 source; `scripts/build_documents.py` builds only manuscript formats. `scripts/verify_theorems.py` produces `theorem_checks.json`. These scripts do not create a full research-code ZIP.
