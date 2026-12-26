# Incremental revision v3.2 — reduction domains and theorem programs

**Author and Framework Developer: David E. Blackwell**  
**19 November 2026**

**No full ZIP was created.** Earlier manuscripts and the packaged v3.0 scientific record remain unchanged.

## Requested restructuring

- **T4C/T4D retained, not duplicated.** Chapters 8–11 are unchanged from v3.1: covariance-orthogonal source geometry, the eta identity, asymptotic threshold theory, source classes and the open physical matter-to-source map remain in place. The entropy-ratio equality remains explicitly a weak-static-source limit.
- **Section 5.8: T3.6 Reduction Domain Characterization.** A new program distinguishes the domains of the proved projection/observable/error theorems from the narrower state-reconstruction certificate. It includes the requested property/status table, fixed-model meaning of maximality, success criteria and counterexample-based failure criteria.
- **Section 19.2: T5 Variational Emergence.** T5A Action Existence and T5B Memory Elimination now have explicit questions, admissible claims, success criteria and obstructions.
- **Section 19.3: T6 State–Metric Coupling.** T6A Joint Variation, T6B Consistency Conditions and T6C Reference Dynamics replace the single generic objective. T6A explicitly accounts for all four variations without discarding the modular constraint.
- **Section 19.4: T7 Information-to-Gravity Matching.** T7A Coupling Structure, T7B Einstein Limit and T7C Observable Deviations specify the missing derivations.
- **Section 19.5: T8 Observational Validation.** T8A Cohort Eligibility, T8B Frozen Protocol, T8C Held-Out Test and T8D Replication are defined as empirical gates, not mathematical proofs of physical truth.
- **Section 19.7: Frontier Table.** Immediately before Chapter 20, the new table separates proved mathematics, conditional operating domains, open physical derivations and unperformed empirical tests. The opening ladder now names the subprograms instead of simply saying “Future target.”
- Chapter 17 now indexes the open bridges rather than repeating the entire list of missing results. Chapter 18 consolidates a duplicated gravity-limitation paragraph and points to the specific T5/T6/T7 obligations.

## Necessary precision in the status tables

1. The existing certificate already covers a **small but finite** source interval, not merely a limiting amplitude or a single sampled trajectory. Larger-amplitude certificates are open extensions, not evidence that every finite-source result is absent.
2. An unrestricted homogeneous relative bound for coherent initial states is **false**, not simply unproved: a coherent perturbation can have zero retained coordinate and positive discarded entropy. Restricted coherent domains or a prespecified absolute budget remain possible research targets.
3. The observable theorems already admit specified **noncommuting GKSL laws**. The open task is extending the particular state certificate, not inventing a noncommuting observable theorem that the manuscript already has.
4. The wider framework already contains a metric and conditional gravity calculations. The missing item is a **joint coupled theory**. Moreover, sigma and K obey the normalized-exponential relation, so their variations cannot be treated as independent unconstrained sectors.
5. Failure of an ordinary single-field local action does **not alone prove that memory kernels are necessary**. The action class and any extended/response-field description must be specified and physically derived.

## Verification and preservation

- All **16 alignment checks** pass on rerun.
- All **26 program-structure/component checks** pass. These include a positive full-rank coherent-state obstruction, a noncommuting modular-variation finite difference and an affine-velocity Euler–Lagrange fixture. They do not solve the open theorem programs or provide empirical evidence.
- T3.1–T3.5 proofs, both many-state benchmark chapters, T4 chapters, technical appendices, deferred empirical-protocol text, bibliography and all 32 inherited numbered equation labels are unchanged.
- Word schema validation and mathematical conversion checks pass. The PDF is a static-math reading copy. LaTeX is structurally parsed, **not compiler-tested**; no page-by-page visual certification is claimed.
- Reserved measurement bodies remain excluded and declarations unsigned. No retrieval, unblinding or confirmatory forecast was performed.

The local manuscript build reads the frozen v3.1 Markdown and the new fragments in `sections/`. Entry point: `scripts/build_documents.py`. Check records: `revision_checks.json`, `alignment_checks.json`, `program_checks.json` and `document_checks.json`. None of these commands packages a full ZIP.
