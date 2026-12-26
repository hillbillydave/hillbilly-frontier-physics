# Unified working manuscript and numerical repair bundle

## Status

This is a documented first consolidation of 29 profile records, with a corpus-level audit and selected tested repairs. It is NOT a complete audit of all 625 record-pages, all references or every original repository. Duplicate records are included in that page total. See `corpus_inventory.md` for coverage and `audit_and_change_ledger.md` for unfinished work. No original publication or source repository was changed or pushed.

## Contents

- `unified_manuscript.md`: one working synthesis, including authored-source citations and the primary CMS data references.
- `audit_and_change_ledger.md`: 36 issue categories, disposition decisions, new findings and complete-audit requirements.
- `corpus_inventory.md` / `corpus_manifest.json`: 29 source records, actual reading coverage, selected version identifiers, hashes, source links and synthesis decisions. Temporary-source paths record audit provenance; persistent DOI/URLs are supplied for recovery.
- `cross_paper_verification.ipynb`: executed, self-contained notebook; 44 named mathematical/numerical checks. Expected counterexamples are included. These are not 44 confirmations of the original claims.
- `cross_paper_results.json`: all named outcomes, four reconstructed Part III histories, material-map values, source digest and 40-test log.
- `repair_core.py`: import-safe validated QSTF numerical helpers, material-map algebra, conservative radial solver and a separately labeled transcription of the Part III numerical appendix.
- `test_repair_core.py`: 40 unit tests of that actual core.
- `prior_cms_repair/`: the previously completed isolated CMS engine, HEPData snapshots, reference results, provenance and its separate 56-test suite.
- `prior_audits/`: selected previously delivered reports used as inherited evidence. These are not newly rerun experiments and do not include every original dataset.
- `SHA256SUMS`: integrity hashes of the archived files, excluding the checksum file itself.

## Run after extraction, without changing directories

With `unified_repair/` visible in your current folder:

```bash
python3 -m unittest discover -s unified_repair -p 'test_repair_core.py' -v
python3 -m unittest discover -s unified_repair/prior_cms_repair -p 'test_odim_fixed.py' -v
```

Run the notebook cells top-to-bottom in a Python kernel to reproduce the 44 named checks and four Part III coefficient histories. The notebook embeds its numerical source and requires no network/files. NumPy, SciPy, SymPy and IPython are needed; Jupyter tooling is needed to execute the notebook. Basic tests use NumPy/SciPy only.

For the separate full CMS run:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 unified_repair/prior_cms_repair/run_audit.py --output cms_rerun.json --runs 200
```

Use explicit output paths. The complete historical PTA, warp and galaxy analyses are NOT rerun by these commands.

## Scientific and numerical limits

QSTF results are residual-weighted statistics, not measured relativistic elapsed times. Smoothing/integration/gap/reference choices remain explicit model choices. The new helpers do not constitute a full timing-file parser, timing fit, wideband analysis or retrofitted replacement for every old export script.

The new radial solver uses cell-centered shell volumes, shared face fluxes, origin zero flux and outer Dirichlet value one. Backward Euler dissipates the selected quadratic energy but remains first-order in time; arbitrary timestep accuracy is not guaranteed. Units are declared model units, not calibrated physical seconds/metres. This is a replacement discretization, not the original Part III trajectory. The separately transcribed appendix preserves its numerical defects for reproduction.

The material inverse solves phenomenological equations at fixed loss, on the requested nonnegative master-channel branch. It is not a unique material recipe, experimental superconductivity or a calibrated critical-temperature predictor.

Neither the new tests nor the inherited audits establish physical emergent time, a causal horizon, a unified gravity mechanism, antigravity, FTL propulsion or a pressure-bearing light device. The candidate scalar action and alternative entropy definitions in the manuscript are NEW model choices, not undisclosed fixes to the original published theory.

## Attribution and rights

The collaborative resonance/warp source papers are credited to David E. Blackwell and Ian Beardsley; final synthesis authorship needs contributor agreement. Original license terms remain in force; no source is silently relicensed by this bundle. The author's peaceful-use preference is preserved. This is not a legal-enforceability opinion. The primary HEPData snapshots retain their CC0 metadata in the separate CMS package. Do not infer experimental endorsement by CMS or any source author.
