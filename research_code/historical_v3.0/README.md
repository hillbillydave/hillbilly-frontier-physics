# Hillbilly Frontier Physics Framework — checkpoint monograph v3.0

**Author and Framework Developer: David E. Blackwell**  
**19 November 2026**

This is one research-program monograph, with the T3 observable-reduction argument leading to the open T4 source-selection frontier. It is not a completed unified physical theory. Conditional state-reduction domains, failed claims and future variational/gravity objectives are explicitly separated.

## Start here

- `paper/full_paper.pdf`: reading copy, rendered from semantic HTML and static mathematical SVG.
- `paper/full_paper.docx`: editable Word manuscript with native equations and an editable bordered final research question.
- `paper/full_paper.md`: canonical assembled manuscript.
- `paper/full_paper.tex`: standalone LaTeX with embedded bibliography; structurally parsed, not compiler-tested.
- `revision_summary.md`: structural changes and scientific qualifications to the master revision prompt.
- `revision_v3.0.patch`: full textual diff from v2.3.

The six parts are Framework Foundations; Observable Reduction; Source Selection; Verification and Reproducibility; Open Problems; and Future Theorem Programs. Thermal, transverse and conditional independent-scalar gravity derivations are retained in technical appendices. All original bibliography entries are retained. Equation labels are updated to their reading order; `revision_checks.json` records the old-to-new map.

## Integrity

Run from the extracted `hillbilly_frontier_full_program/` root:

```bash
python3 verify_integrity.py
```

`MANIFEST.json` records payload hashes and sizes. `SHA256SUMS` also includes the manifest hash. Their self-reference exclusion is documented in the manifest. Historical manifests under `history/` describe those historical releases, not the current root payload.

## Reproduce the monograph checks

```bash
python3 co-scientist-outputs/full-program-paper-2026-11-19-v3.0/scripts/verify_monograph.py
```

These are 20 synthetic consistency checks, not observational tests, a physical bath derivation or a formal proof-assistant certification. They deliberately include a nonaffine residual witness and checks rejecting overly strong threshold interpretations. Their separate record is `monograph_checks.json`.

## Rebuild the manuscript formats

```bash
python3 co-scientist-outputs/full-program-paper-2026-11-19-v3.0/scripts/build_documents.py
```

The source consists of `sections/monograph_core.md`, the assembly script and the frozen v2.3 manuscript. In an extracted distribution the assembler reads `history/v2.3/paper/full_paper.md`; in the originating workspace it can read the preceding v2.3 ZIP. The script inserts retained technical material, updates references/labels and checks the bibliography. The full assembled Markdown is also supplied, so reading does not require assembly.

Dependencies are Pandoc; Node with `docx` and `mathjax-full`; Python with `lxml`, `pypdf` and WeasyPrint, plus NumPy/SciPy for the synthetic checks. PDF rendering also requires the system libraries/fonts used by WeasyPrint (including Pango and DejaVu). `apps/manuscript-export-support/` records the additional rendering dependencies; `pdf_render_checks.json` records the renderer version. Installed third-party libraries and the host runtime are not redistributed. Host-provided Word schema validation is run when available; its original build log is included.

The reading PDF is not generated through DOCX import and is not represented as LaTeX-compiled. The closing question is a bordered prose paragraph in Word because the converter's boxed text-array equation was schema-invalid. Mathematical equations remain native Word mathematics. `document_checks.json` distinguishes the prose callout from its PDF/LaTeX display representation. Validation checks syntax, schema and conversion counts, not a full page-by-page visual certification.

Recreating the ZIP with `build_package.py` requires the preceding v2.3 ZIP at the path declared in that script. That external base archive is not recursively embedded; its manuscript/metadata and inherited scientific payload are preserved directly in this release.

## Historical scientific reproduction

The root `reproduction_report.json` retains the ten successful isolated component runs of **18 November 2026**. They were not silently rerun or redated for this rewrite. Chapter 16 lists the verifier entry points and component counts; the earlier full guide is preserved at `history/v2.3/README.md`. Scientific verifier scripts may intentionally rewrite result files, so reproduce them in a separate extracted copy after checking original hashes.

Available research code, notebooks, prior test records, application source and data snapshots are inherited byte-for-byte. Three historical app directories have only surviving dependency records; their missing UI source is not claimed recovered. Available app interfaces may require the Co-scientist host, while the documented numerical verifiers are standalone. Some legacy real-input commands require raw uploads not redistributed here. Long galaxy ensembles, legacy application calculations and the original long GPU run are not claimed rerun.

## Preservation, data boundary and attribution

Earlier manuscript snapshots are under `history/v2.0/`, `history/v2.1/`, `history/v2.2/` and `history/v2.3/`. Current scientific statements are in `paper/`; old source files preserve their original wording as provenance. Parent releases remain unchanged.

Reserved PPTA measurement bodies are excluded. No command here automatically retrieves/unblinds them. The earlier hash-only byte access is disclosed in the cohort ledger; it is not asserted to prove investigator ignorance. Exposure declarations remain unsigned and confirmatory eligibility/protocol gates remain open. No new measurement outcomes, new public software deposit or DOI are claimed.

Framework authorship is David E. Blackwell's. Established mathematical methods, datasets and specific resonance/field sources retain their original credits and notices. Computational/editorial AI assistance is disclosed in the monograph. This is a full available research-code archive, not a blanket relicense or a redistribution of all private uploads or third-party software.
