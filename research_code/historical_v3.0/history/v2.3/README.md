# The Hillbilly Frontier Physics Framework — full paper and available research code

**Version 2.3 · 19 November 2026 · Working draft, not a validated unified physical theory.**

The Hillbilly Frontier Physics Framework is the overarching research program developed by David E. Blackwell. ODIM, QSTF, the Hillbilly TOE Foundry, closure and response benchmarks, Holagraph architectures, warp/resonance research and related projects are interconnected components. The manuscript is one component of that continuing program, not a claim of a completed unified physical theory.

## Start here

- `paper/full_paper.pdf`: full reading copy.
- `paper/full_paper.docx`: editable Word version with native equations.
- `paper/full_paper.md`: text source.
- `paper/full_paper.tex`: standalone LaTeX source, full bibliography embedded.
- `LATEX_README.md`: LuaLaTeX/Overleaf instructions and compiler-testing limits.
- `revision_summary.md`: certificate scope, alignment and checkpoint-organization changes.
- `revision_checks.json` and `revision_v2.3.patch`: equation/reference preservation and the exact manuscript diff.
- `reproduction_report.json` and `reproduction_logs/`: original 18 November rerun commands, statuses and limitations.
- `MANIFEST.json`: payload file sizes and SHA-256 hashes; `project_inventory.json`: inclusion policy and coverage.

The manuscript integrates the initial framework audits, operational information geometry, QSTF definitions and software, the original nonminimal gravity variation, signed-coordinate choices, thermal C1 benchmark, T2 limitations, general adjoint observable-closure theorem, fixed-rate and source-dependent many-state tests, radial models, reserved-cohort gate, and collider/galaxy/resonance/optical/warp applications. Historical reports remain available rather than overwritten.

## Integrity first

Extract the ZIP, use its `hillbilly_frontier_full_program` folder as the working directory, then run:

```bash
python3 verify_integrity.py
```

Hashes verify the distributed snapshot, not physical validity or an author signature. Run this before scientific verifiers: verifiers intentionally rewrite their own result JSON files. `MANIFEST.json` and `SHA256SUMS` are outside the manifest's self-referential hash list; `SHA256SUMS` separately includes the manifest hash.

## Reproduce selected components

Run each command from that same extracted folder. The recent models use Python, NumPy, SciPy and SymPy. The full plotting/data scripts also use pandas, Matplotlib, requests and other module-local dependencies. `requirements.txt` records versions of the main dependencies used here; historical folders retain their own requirements and environment records. Install dependencies into an isolated environment with an appropriate package manager; Co-scientist installations must use its approved installer.

```bash
python3 co-scientist-outputs/gravity-derivation-v1/verify_gravity.py
python3 co-scientist-outputs/thermal-closure-c1-v1/verify_thermal_closure.py
python3 co-scientist-outputs/reduction-t2-v1/verify_reduction.py
python3 co-scientist-outputs/many-state-gksl-t3-v1/verify_many_state.py
python3 co-scientist-outputs/source-dependent-gksl-t3-v1/verify_source_dependent.py
python3 co-scientist-outputs/qstf-workflow-v2/software/qstf_cli.py self-test
python3 co-scientist-outputs/qstf-confirmatory-cohort-v1/scripts/verify_record.py
```

The preserved 18 November report also covers shared-core/CMS unit tests and the v1.1 bridge verifier. It does not claim every legacy simulation was regenerated. The 300,000 galaxy stress draws are included with the original seeds, distributions and source snapshots; these are stress/prior-predictive ensembles, not posterior draws. An earlier standalone uncertainty ZIP is omitted only when all 18 contents match the included unpacked files byte for byte.

## Full-code scope and historical material

All available research code/notebooks from the project output trees and available application source are supplied. Paths mirror the workspace to preserve relative references. Small historical ZIPs are retained because some contain unique scripts, release records or the frozen Git bundle. The QSTF release ZIP contains its historical Git bundle and exploratory reproduction helper; regression self-tests do not need private uploads. Old development/real-input commands may require external original inputs that are not redistributed.

The available `apps/refineYourWarpBubbleModel/solver.py` is a standalone numerical source; its notebook and front-end source are supplied. The front end depends on Co-scientist host components, which are not third-party packages bundled here. Three other historical app directories contain only their surviving requirements records; no missing UI source is claimed recovered. Installed packages, host services, caches, build products and `.git` directories are excluded. This is not an export of an entire private account.

The original informational-gravity source PDF is included at `.academia-profile/pdfs/academia-164986777.pdf` because the gravity provenance verifier hashes that exact source path. No other profile metadata is bundled.

## Reserved-data boundary

The reserved PPTA measurement bodies were not requested, opened, copied or bundled. The 26-file/13-source cohort manifests, hashes, access-history audit and offline metadata verifier are included. Existing declarations remain unsigned and no confirmatory outcome result is created. Previously inspected public/development exports are distinct from that reserved cohort. Raw uploaded collections and credentials are not included. Package membership is restricted to project outputs, available app source and the single provenance PDF.

## Rebuild the manuscript

From the extracted folder:

```bash
python3 co-scientist-outputs/full-program-paper-2026-11-19-v2.3/scripts/build_documents.py
```

This needs Pandoc, Node with `docx` and `mathjax-full`, WeasyPrint with its system Pango libraries, `lxml` and `pypdf`. Additional rendering dependencies are recorded in `apps/manuscript-export-support/`. It writes fresh files under the corresponding `co-scientist-outputs/full-program-paper-2026-11-19-v2.3/` path, leaving the distributed `paper/` snapshot intact. The schema validator is optional outside Co-scientist and its execution status is recorded. Source formulas are preserved as editable Word mathematics; no page-image layout certification is claimed.

## Interpretation, attribution and rights

A = verified mathematical statement in its stated model; B = conditional physical assumption; C = unresolved; D = failed stronger claim. Passing formal tests, including counterexamples, does not validate gravity, spacetime, superconductivity or propulsion. T3 derives observable response/closure, not an effective action or an F(phi)R coupling. Physical source, bath, state/reference and gravitational matching remain separate obligations.

David E. Blackwell is the Author and Framework Developer of this single-author research program. Framework development, adopted definitions, benchmark choices, theorem hierarchy and interpretations are his responsibility. Specific Beardsley source credits and computational/editorial tool-use disclosure do not imply co-development of the framework. Funding and competing-interest statements still require author completion. Original datasets, quotations, papers and source snapshots retain their existing rights/notices; this archive adds no blanket license and creates no DOI or public deposit.

## Current manuscript versus frozen development records

`paper/` contains the current v2.3 manuscript in PDF, Word, Markdown and LaTeX. `history/v2.2/` contains the preceding manuscript and metadata; earlier snapshots remain under their own historical paths. Old source records retain their original wording and hashes, rather than being rewritten as current scientific claims.

Part I contains the framework foundations and controlled-response argument. Part II clearly separates Sections 13–15 as supplementary checkpoint material: radial replacements, software verification and archival access history. Part III contains applications, research priorities and synthesis. Original section numbers remain usable.

The certificate now states its instantaneous-rate assumption in the theorem text. The source-selection mechanism remains open. Near scalar zeros, the added mixed absolute/relative error convention is a proposed reporting rule with a prespecified absolute entropy budget, not a certificate proved for an arbitrary sign-changing history. See `revision_summary.md` and `revision_v2.3.patch`.

All 187 display equations and the complete bibliography are unchanged. Existing scientific code/result payloads are byte-preserved. The original ten-component test record remains dated 18 November; it is not a new test run for this manuscript revision.

**LaTeX:** use `LATEX_README.md`. No TeX compiler is available here. The source was structurally parsed, but compilation and its layout are untested. The reading PDF uses semantic HTML, self-contained MathJax SVG and WeasyPrint to preserve equations and table structure. It is not a DOCX-import PDF. Targeted pages were visually checked; this is not a full page-by-page certification.
