# Incremental revision v3.1 — T4 alignment stability and thresholds

**Author and Framework Developer: David E. Blackwell**  
**19 November 2026**

**No full ZIP was created.** Version 3.0 and its archive remain unchanged. These are working manuscript corrections while revision continues.

## Implemented

- **Chapter 10 / T4C:** orthogonal source decomposition, full proof of the exact alignment identity, eta corollary, small-contamination expansion with an exact remainder, degenerate cases and boxed summary identities. The previous covariance-optimization result is retained as Section 10.4 rather than lost or confused with the new theorem.
- **Chapter 11 / T4D:** the leading weak-static error equals eta; a necessary-and-sufficient asymptotic threshold theorem; exact 1%, 5% and 10% thresholds; and the finite-source consequence when a strict tolerance margin exists. The universality research program remains explicitly open. Existing descriptive tiers and source classes are retained as diagnostics.
- **Section 8.2 / T4E:** matter-to-source mapping is the dominant missing physical link. The new research ladder groups Foundations, Alignment, Emergence and Validation, marking T4C and the stated T4D result proved while T4A/T4B/T4E remain unresolved.
- The abstract, final scientific position and future-priority section are aligned with these changes.

## Precision retained in the proofs

Covariance has an identity null direction, so it is an inner product on centered operators or the quotient by identity shifts. Symmetrized covariance is used for general Hermitian observables; it agrees with ordinary covariance in the commuting benchmark. Positive source variance is required, and eta additionally requires a nonzero aligned coefficient.

The entropy equality is **a weak-static-source limit**, not a general finite-source equality. Eta is orthogonal variance divided by **aligned** variance; the orthogonal fraction of **total** variance is eta/(1+eta). The exact threshold fractions are 100/101, 20/21 and 10/11; rounded-down decimals must not replace these in certification.

The universality section specifies that a limiting parameter and meaning of genericity are needed. O(1) alone does not exclude a sequence tending to zero, and failure of vanishing contamination alone does not prove that tuning is the only physical alternative. The stress-tensor-to-source arrow remains a target requiring microscopic interaction/probe/reference information, not an assumed universal function of the stress tensor alone.

## Checks and formats

Sixteen focused synthetic checks pass, including 100 Hermitian-source decomposition fixtures, identity-shift invariance, the small-contamination remainder, asymptotic thresholds and a finite-source counterexample to an exact eta equality. Results are in `alignment_checks.json`; these are not new observations or physical source derivations.

The 71-page PDF contains static mathematical SVG. Word schema validation passes with native editable mathematics. LaTeX passed structural parsing, but no TeX compiler was available; compilation/layout is not certified. The bibliography and 32 inherited numbered equation labels are unchanged. Historical scientific code/results, measurement restrictions and original research-run dates remain intact.

The local build entry point is `scripts/build_documents.py`; it reads the frozen v3.0 Markdown plus the focused source fragments in `sections/`. It does not create an archive. The complete assembled working source is `full_paper.md`.
