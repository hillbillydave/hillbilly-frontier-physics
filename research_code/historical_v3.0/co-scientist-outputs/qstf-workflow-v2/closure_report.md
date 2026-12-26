# QSTF workflow v2 — supported-path repair and software freeze

**17 November 2026 · Software verification, not a predictive test**

## Outcome and exact boundary

An isolated, import-safe replacement now drives the known narrowband residual-export workflow from ingestion through the shared numerical core to deterministic exports and reports. Strict wideband FORMAT 1 inspection also runs end to end. The replacement passes **76 regression tests** and has been exercised on the actual supplied collection. Its source is frozen in a clean **local** Git commit:

`4f65315751ddb766eeafb07d32cf70b532703452`

This is a software checkpoint, not a public repository publication, registered study, original-author historical implementation, timing-model fit or physical validation. The original three prototypes and all uploaded source files remain unchanged. They are historical artifacts and retain their old import-time behavior; use the new entry point instead.

**Supported parser/export gate: closed for the listed formats. Overall empirical-readiness gate: still incomplete.** Full timing-engine evaluation, causal forecast-feature construction and the held-out study remain open.

## Actual-input results

| Check | Result |
|---|---:|
| Supported residual exports parsed | 136 |
| Epoch-averaged rows | 20,235 |
| Full residual-export rows | 676,472 |
| Baseline source/residual-field summaries | 91 |
| Reproduced sensitivity settings | 728 |
| Maximum relative ratio discrepancy versus prior audited CSV | 1.8705076748×10⁻¹⁴ |
| Declared software-comparison tolerance | 10⁻¹¹ relative |
| Wideband timing files inspected | 76 |
| Active wideband TOAs | 24,057 |
| Commented TOA-shaped rows | 6,336 |
| Associated NTOA counts matching active rows | 76/76 |
| Exact input-file records rehashed after execution | 288 |

The 91 summaries include unwhitened and provided-white processing variants; they are not 91 independent pulsars. Likewise, full/averaged files and telescope variants overlap. Wideband NTOA agreement is only a metadata consistency check.

The output schema is explicitly v2: column names/units and selected descriptive fields differ from the legacy exports, and the old ranking plot is not reproduced. Compatibility here means keyed agreement of the 728 ratio calculations, not byte identity with the old CSVs or reports. Downstream consumers must use the new schema.

Both real-data commands were run twice from the frozen checkout. All **five residual CSV/report files** and **three wideband CSV/report files** reproduced byte-for-byte. The manifest records a changing execution timestamp by design; its numerical/report output hashes remain reproducible. Candidate-window output remains empty for the previously declared interval; no replacement candidate or new search was selected.

## Path inventory and repair decisions

All paths below are relative to `co-scientist-outputs/`.

| Known path | Disposition |
|---|---|
| `qstf-real-data/analyze_residuals.py` residual schemas, time smoother and summaries | Replaced by the actual shared `qstf_io` and `qstf_core` used by the new CLI and tests |
| Same script's CSV/report generator and candidate search | Explicit configuration, common validated records and transactional outputs; report no longer drifts from its generator |
| Same script's exploratory ranking figure | Not regenerated or repurposed as evidence; historical figure retained unchanged |
| `qstf-wideband/inspect_wideband.py` TOA/flag parsing and model association | Replaced with fail-closed supported FORMAT 1 metadata inspection and explicit `.par` association checks |
| `qstf-testing/run_synthetic_tests.py` duplicate helper implementations | New tests import the actual observational numerical module; historical Monte Carlo is not silently rerun or reinterpreted |
| `unified-research-audit/repair_core.py` QSTF subset | Focused equivalent numerical contract extracted into this observational workflow; unrelated scalar/material/radial code is not imported |
| `qstf-implementation-audit/audit_implementation.py` | Historical diagnosis/reproduction harness, not a production entry point; retained unchanged |
| Original-author timing/analysis implementation | Not recovered; no claim to certify missing or undiscovered code paths |

This is the inventory of known workspace paths, not a claim to have located every external implementation.

## Defects closed within that scope

1. Explicit finite/range/shape checks replace reliance on assertions, including under optimized Python.
2. Reference, boost, floor, width and smoothing contracts are shared by real and synthetic callers.
3. Column units and white-residual presence come from exact supported headers, not guessed numeric widths alone.
4. Malformed active rows and nonfinite metadata fail with file/line diagnostics. Missing flag values cannot be replaced by the next option name.
5. Conflicting duplicate-time smoothed values fail; agreement uses declared relative tolerance 10⁻¹².
6. Imports do not launch analyses or write research outputs. Ordinary Python bytecode caches are separate from analysis side effects.
7. Reports and CSVs are generated from the same records. Unknown configuration keys and duplicate settings fail.
8. Inputs/outputs/configuration are explicit. Existing output directories are never overwritten; a failed run does not publish a partial output directory.
9. Input/configuration/source hashes, code identity and output hashes accompany each run. Legacy-source hashes were checked unchanged.

Tests cover realistic synthetic `.res`, `.tim` and `.par` fixtures, analytic numerical controls, adversarial malformed rows, CLI failure exit codes, output preservation, import behavior, optimized Python, and end-to-end report/export reproducibility. Their count is not a code-coverage percentage or a claim that every possible invalid syntax has been tested.

## What is deliberately not closed

- **Timing engine:** `.tim` arrival times, TOA errors and DM estimates are not residuals. The `.par` reader extracts selected metadata, not a full timing model. INCLUDE/selection/time-changing directives fail instead of being approximated. Proper model evaluation still needs an independently validated runtime, ephemerides, clocks and observation selection.
- **Causal prediction:** the exploratory smoother is centered and uses all rows passed to it. Future prediction requires cutting history before smoothing, an explicit forecast-origin feature extractor and tests proving future outcomes cannot change features.
- **Untouched confirmation:** this collection and its summaries have already been explored. Re-splitting overlapping exports does not erase that history. Full-span post-fit residuals can also carry information from future observations through fitted timing/noise parameters.
- **Scientific baseline:** no fitted timing/noise baseline or augmented predictive model was run. The 728 comparisons establish compatibility with prior arithmetic, not predictive improvement.
- **Other research programs:** no new ODIM-U joint variation, galaxy fit, atmospheric forecast, material reproduction or contributor/legal review was completed here.

## Reproduction and archive

The release ZIP contains the nine frozen source/configuration/documentation files, a portable Git bundle, the unit-test log, actual generated CSVs/reports/manifests, all 728 old/new ratio comparisons, the prior reference CSV, release metadata and checksums. It excludes the original uploaded input files; exact input hashes and existing workspace locations identify them.

`software/README.md` gives commands. Every new output location must be absent before running. The Git bundle preserves the commit independently of a source-only ZIP; restoration is described in the archive README. Version pins record the tested environment, not cross-version certification.

Read `next_test_gate.md` before treating the source freeze as permission to run a confirmatory study. No preregistration or held-out result has been represented as complete.
