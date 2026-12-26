# Version 2.3 — certificate scope, alignment and checkpoint organization

**Author and Framework Developer: David E. Blackwell.**  
**Date: 19 November 2026**

- **Section 12.5:** the certificate statement itself now specifies the instantaneous-rate reset model. Arbitrary measurable histories are model inputs, not a derivation that a microscopic Markovian bath can follow arbitrarily rapid physical driving.
- **Section 12.6:** the mixed convention Delta <= delta_rel D_red + epsilon_abs supplies a nonsingular error-reporting criterion at scalar zeros. The absolute entropy budget must be fixed before evaluation; this is not a newly proved certificate for sign-changing histories.
- **Section 12.7:** a derivation target now calls for a microscopic model that fixes M and the reference construction that fixes K, then computes the rate law and covariance. The status table explicitly says the source operator is an input.
- **Notation:** the curvature norm, nonzero-E condition and both negative exponents are typeset as native mathematics. The short fixture heading and scalar-zero sentence were rewritten. The v2.2 Markdown already had correct negative exponents and no duplicated 'there' fragment; native mathematics removes export ambiguity rather than changing those numerical results.
- **Organization:** Part I contains framework foundations and controlled response; Part II separates Sections 13–15 as supplementary checkpoint/reproducibility/provenance material; Part III contains applications and synthesis. Section and equation numbering are retained.

All 187 original display equations and the bibliography are unchanged. Five inline math expressions improve notation and state the new error-reporting convention. Benchmark dynamics, source assumptions, executable research code, result records and reserved-data restrictions are preserved. The original ten-component research rerun report retains its 18 November date; this revision does not claim a new research test run or a derived microscopic bath law.

The package includes PDF, Word, Markdown, standalone LaTeX, inherited code/notebooks/results, previous manuscript snapshots, exact diffs and verified integrity hashes. The PDF exporter was replaced after spot checks exposed missing equations and disrupted table layout in the old DOCX-import path. The new reading copy uses semantic HTML, 192 self-contained MathJax SVG expressions and WeasyPrint; targeted pages were visually checked. Equation-label paragraphs are exported literally rather than interpreted as ordered lists. LaTeX was structurally parsed but not compiler-tested here. Prior releases remain unchanged.
