# v4.8 → v4.8.1: first technical and rendering audit

**Author and Framework Developer:** David E. Blackwell  
**Date convention:** 20 November 2026 UTC  
**Scope:** Corrections plus all-page mechanical screening and targeted visual inspection. **This is not completion of a 193-page manual mathematical/visual audit.**

## Executive finding

The reported stale version statement was real. It is corrected in v4.8.1, with v4.8 preserved. Investigator eligibility/exposure declarations are now explicitly pending and distinguished from confirmed funding/competing-interest statements. A current-edition deposit candidate groups the matching artifacts and identifies the v3.0 research archive as historical; nothing was uploaded publicly.

The audit also found a separate objective rendering defect: **equation (16) was on page 129, while its label was stranded on page 130** in v4.8. A PDF-builder rule now keeps all 32 legacy numbered formulas with their labels, including intervening domain text where relevant. Equation (16) and its label are together on v4.8.1 page 130. Short tables are kept intact; the four-row terminal-diagnostic table is now together on page 131. Mathematical formula contents and numbered labels were not changed.

The first pass also confirms remaining literal mathematical notation and out-of-order table numbering. Those are listed below rather than silently changed in this small correction.

## Exactly what was checked

| Layer | Coverage | What it establishes / does not establish |
|---|---|---|
| PDF geometry/resources | All **193 pages of v4.8**, and independently all **193 pages of final v4.8.1** | Object bounds, font-resource metadata and local destinations; not visual readability or semantic correctness |
| Manual visual review of v4.8 | **28/193 pages** | Targeted old-edition evidence; 165 remain unreviewed in this pass |
| Manual visual review of final v4.8.1 | **16/193 pages** | Actual final-build images; 177 remain unreviewed |
| Pandoc mathematics inventory | **373 displays + 759 inline objects = 1,132** | Every recognized math object is inventoried; plain-text equations are not all recognized math |
| Final PDF layout-box inventory | All **1,132 math images** | Every recognized math image was placed; none extends beyond the horizontal body bounds in the tested layout |
| Numbered formula/label association | **32/32**, labels 1–32 | Same-page association checked in actual final layout; no mathematical proof is implied |
| Finite scientific regression | **218 checks** in six existing suites | The unchanged finite fixtures still pass; not global theorem verification or physical validation |
| Editable Word | All 1,132 native math objects; full local schema validation passed | Structural validity, not Word pagination certification |
| Standalone TeX | Exported and Pandoc-parsed | Not compiled; no TeX-engine pagination claim |

**v4.8 visual pages:** 1, 14, 20, 43, 51, 57, 61, 75, 88, 89, 90, 91, 97, 106, 112, 124, 128, 130, 136, 137, 138, 141, 159, 162, 163, 169, 171, 193.

**Final v4.8.1 visual pages:** 1, 61, 88, 90, 91, 129, 130, 131, 138, 139, 140, 141, 142, 163, 169, 193.

No earlier v4.7 review coverage or intermediate v4.8.1 image review is silently transferred to the final PDF. The ledger contains separate edition/page rows. Absence of a flag does not mean manual review passed.

## Findings and dispositions

### F01 — Stale current-edition statement: corrected

Appendix J.3’s “this version 4.7 monograph” is now “this version 4.8.1 monograph.” Current-edition artifact references and title/footer versions were updated. Historical discussion of the **v4.7 identity reconciliation** remains historical; replacing every older version string indiscriminately would corrupt that provenance.

### F02 — Ambiguous investigator/author declarations: clarified, not falsely closed

FC11, Appendix I.3 and Appendix J.2 now distinguish:

- **Confirmed:** self-funding and the author’s reported absence of competing interests, with potential license benefits disclosed.
- **Pending:** each relevant investigator’s exposure history, source-by-source eligibility decisions, required scientific controls and authorization for a properly frozen confirmatory comparison.

The existing form is `co-scientist-outputs/qstf-confirmatory-cohort-v1/author_access_declaration.md`. It remains uncompleted. An honest declaration must cover known exposure and uncertainty; it cannot be inferred from publication approval, a funding statement or a request to proceed. The archival access history was read as a record; **reserved measurement bodies were not retrieved or reopened**.

The flags remain false. This means **not certified/not authorized**, not proof of misconduct. No investigator signature, untouched-cohort claim, registration, numerical decision threshold or execution permission was invented. Publishing a clearly labeled research-program account and authorizing a confirmatory study are different decisions.

### F03 — Artifact/deposit relationship: staged explicitly; public deposit still pending

The limited current-edition deposit candidate identifies the PDF, matching editable/source files, verification supplement, source-format kit and license/rights notices by role, byte size and SHA-256. Its README distinguishes the historical file `full-program-paper-2026-11-19-v3.0/full_program_paper_and_code_v3.0.zip`; that historical full-program archive is **not bundled or represented as containing v4.8.1**.

The manuscript’s Appendix J.3 describes this relationship. The candidate is not a full-program code archive, public registration, verified public download or issued DOI. Repository license-metadata mapping, third-party clearance, author-approved public release and retrieval/run testing remain open. No public DOI for the historical monograph archive was guessed from another paper’s DOI.

### F04 — Equation-label separation: corrected in PDF rendering

The source stores numbered labels as separate paragraphs. This allowed a formula/label page split in G.1. The revised PDF renderer checks every one of the 32 labels against its corresponding formula’s actual page. For equation (9), it also retains the intervening domain condition; it does not assume every label immediately follows its display.

The final geometry check verifies all 32 pairs share one page. Twelve short tables receive keep-together styling to avoid fragmenting a short table when nearby formulas move. This is a PDF rendering repair. **Word and external TeX pagination are not certified by this rule.**

### F05 — Literal inline notation: confirmed and still open

There are **134 candidate source paragraphs** under the stated lexical detector—not 134 adjudicated errors. The detector strips recognized dollar-delimited math and code, then looks for plain-text subscripts, caret/exponential forms and trace expressions. URLs, prose conventions and valid named quantities can still be false positives; manual adjudication is required.

Confirmed examples include:

- **§12.3 / v4.8 p43:** literal `f_ret`, `τ_ret` and `r_KM²=(1+η)^(−1)` next to typeset formulas.
- **Appendix E.7 / v4.8 p124:** `M = Σm_nP_n` is not written as one typeset mathematical expression.
- **Appendix G.2–G.3 / v4.8 pp130–131; final v4.8.1 pp130–131:** plain `κ_f`, `κ_E`, `Δ_r`, `E_h` and caret/braced iterate expressions coexist with correct displays.
- **Appendix O.1 / v4.8 p159:** canonical-reference and trace-normalization prose mixes unformatted operators with native mathematical objects.
- **Appendix O.4 / both editions p163:** the scalar relaxation example uses literal `e^(...)` and splits an expression between plain text and inline math. This should be one properly typeset formula.

A next notation pass should convert whole expressions, not individual symbols piecemeal, and verify equality of the mathematical expressions before/after. Mathematical symbol overloading must be checked locally: Appendix G already warns that its shell mass/stiffness matrices M/K are not the source/modular operators of earlier chapters. Do not perform global symbol replacement without those domains.

### F06 — Table numbering order: confirmed and still open

The three explicitly numbered captions appear as **Table 2 (F.5), Table 1 (G.2), Table 3 (I.1)**. That is inconsistent for a single global sequence, though their local data meanings are stated. A future editorial pass should use appendix-local numbering (for example F.1/G.1/I.1) or a consistent global order and update references. Numerical values need not change.

### F07 — Apparent missing glyph: resolved as a detector false positive

The only square/replacement-glyph candidate page was **61**. Inspection in both editions shows the square is the intended **d’Alembertian □**, not evidence of a missing font glyph. The detector is not a missing-glyph proof: vector math and clipping inside a valid bounding box can evade it. Font-resource descriptors indicate embedding for all encountered fonts; this is metadata evidence, not proof of every glyph’s visual fidelity.

### F08 — Final license page: original header-only page retained

PDF page **193** is sparse, containing the repeated license header rather than substantive new terms. It is the final page of the supplied original 23-page license. It is retained to keep the original license delivery intact, not presented as a newly written scientific page. The standalone license remains byte-identical, and appended decoded page-content streams match the original. Its legal issues and Article VIII benefits are unchanged; no X.2 amendment was authorized.

### F09 — Diagrams: limited scope documented

The Markdown AST has **no standalone image nodes** and seven displayed arrow-chain candidates. The informational dependency chains are mathematical diagrams, not empirical plots or device schematics. The reviewed frontier chain explicitly says it is an obligation diagram, not a proved functional composition. All recognized math-image placements were checked, but all seven diagrams’ scientific semantics have **not** received a separate complete proof audit. No absent scientific figure is claimed to have been reviewed.

## Mechanical results and limits

Neither PDF has a detected text/vector/image object outside its physical page box under the 0.5-point tolerance. All 55 internal-destination annotations resolve to pages or named destinations. **External URLs were not revalidated** by this local-link check. No undefined R/W/D bibliography labels were found by the stated source-label matcher; that is not a claim-support or priority audit.

The page scan does not detect every overlap, unreadably small glyph, incorrect sign, mistaken reference, inaccessible SVG representation or invalid theorem. Final math-image placement has no horizontal body-bound candidates and no display-image height below the 9-pixel screening threshold; neither threshold is a scientific accuracy or legibility guarantee. Mathematical SVG is visual rather than a complete accessible semantic replacement for MathML; the editable Word objects provide a separate native representation.

## What remains for the requested full audit

1. Review the **177 remaining final-PDF pages** visually, logging actual defects and preserving exact edition/hash coverage.
2. Adjudicate the 134 raw-notation candidates; review symbols/units/domains and cross-references across all sections.
3. Verify every displayed equation’s derivation, signs, normalization, limit assumptions and role in its proof. The 373-item inventory is a checklist, not a passed-proof register.
4. Check all seven arrow diagrams against the actual dependency claims; decide whether any genuine figure is needed rather than implying one already exists.
5. Rebuild and repeat page/label/table checks after notation fixes; review Word and compiled TeX separately if those formats are to be published.
6. Close author/legal/public-release decisions without promoting archival reservation into preregistered or held-out validation.

**Recommended next pass:** a versioned notation-and-proof pass, beginning with §§12–15 and Appendices G/O, while completing the explicit pending page ledger. This v4.8.1 correction is useful but is not a substitute for that work.
