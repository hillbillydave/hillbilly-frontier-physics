# QSTF external-cohort reservation and outcome-access record

**Status: 13-source candidate cohort selected and input hashes fixed; human exposure declarations pending. Not yet certified untouched, preregistered or analyzed.**

## Selected distribution

Use the institutional **Parkes Pulsar Timing Array Third Data Release, part 1, version 2**, DOI [10.25919/j4xr-wp05](https://doi.org/10.25919/j4xr-wp05), collection `csiro:59374v2`, internal collection `59423`. The selected directory is `/ppta_dr3/toas_and_parameters/all/`. CSIRO metadata reports **Creative Commons Attribution-ShareAlike 4.0 International** licensing.

The uploaded QSTF v2 paper already reports NANOGrav and EPTA use; that reported history is not treated as a clean confirmatory holdout. Source overlap was checked locally rather than assuming a different observatory guarantees independence.

This is an external **archival** cohort. It could support a blinded historical forecast evaluation after the remaining study gates are closed; it is not newly collected prospective observing data.

The associated GitHub distribution and second CSIRO deposit were inspected by metadata only. They are not substituted or merged: the GitHub primary files differ in byte sizes, and the institutional directory lacks one timing file present on GitHub. The selected institutional distribution supplies both primary files for every reserved source.

## Deterministic selection, before outcome inspection

1. Start with all 32 source identifiers represented by primary `SOURCE.par` filenames in that directory. Do not select fitted-noise variants.
2. Require a matching primary `SOURCE.tim` filename.
3. Exclude a source if its normalized identifier appears in the frozen, pre-selection local filename census or bounded text-identifier audit. Normalize the explicitly recorded B/J aliases.
4. Include **every** remaining source. No residual magnitude, QSTF ranking, noise estimate, performance score or favorable subset is used.

The completed local census covered **2,422 file paths**, with **207 bounded text files** searched for identifiers outside the raw-upload directory. Raw-upload filenames—including alternate, template, noise and model paths—were considered even when their measurements were not previously analyzed. This caught **J0125−2327**, which a top-level residual-only exclusion would have missed.

Nineteen sources were excluded for local identifier evidence. J1741+1351 additionally lacks a primary timing file in this institutional directory. The result is **13 sources**:

| Reserved source | Input identity |
|---|---|
| J0711-6830 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J0900-3144 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1017-7156 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1045-4509 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1125-6014 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1446-4701 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1545-4550 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1603-7202 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1824-2452A | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1902-5105 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J1933-6211 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J2129-5721 | Primary `.tim` and `.par`, exact SHA-256 recorded |
| J2241-5236 | Primary `.tim` and `.par`, exact SHA-256 recorded |

All 32 decisions and their local-evidence paths are preserved in `cohort_manifest.json`; the full local audit is inside the audit bundle. Source-name separation is not proof of statistical independence: common ephemeris, clock, telescope and astrophysical processes still require appropriate treatment.

## Exact hashes without reading measurement values

The source-selection intent was written and SHA-256 identified **before any selected file transfer**. Complete bodies of the 26 selected files were subsequently streamed through SHA-256 without decoding, parsing, displaying or saving them. All HTTP transfers succeeded and matched the published byte sizes: **15,262,386 bytes in total**.

These are newly computed **SHA-256(file bytes)** digests, not published repository checksums, Git blob identifiers or signed-URL signatures. `cohort_manifest.json` records the filename, repository file ID, size and digest for each file. Future retrieval must match these hashes exactly; a mismatch stops the study rather than silently updating the input version.

**Bytes were accessed. Measurement values were not inspected.** The ledger records that distinction explicitly. No numerical timing values, model parameters, residuals, QSTF features, rankings, forecasts or scores from this cohort were interpreted or displayed. No measurement bodies are included in the audit bundle.

The `.par` hashes identify supplied model files for provenance only. Full-span fitted timing/noise parameters are **not authorized forecast inputs**, fixed priors or reference solutions. A valid pre-origin timing/noise construction remains a separate gate. Template/calibration provenance, release selection and model initialization also require a future-information audit. Exact hashes identify files; they do not establish causal data generation or scientific eligibility.

## What the access audit can and cannot establish

`outcome_access_history.json` distinguishes prior development exposure, two incomplete local-scan attempts, the successful bounded identifier census, existing-document review, metadata discovery and all 26 digest-only transfers. Exact transfer timestamps are recorded. Earlier activity is summarized with unknown exact times, not assigned fabricated timestamps.

The entire 35-page uploaded QSTF v2 paper was read for the local exposure assessment; its named-source examples added no candidate exclusions. This does not certify the remaining papers, PDF/archive contents, large skipped text, private notebooks, other computers or collaborator knowledge. Common B/J aliases were normalized, but a complete external alias catalog was not audited. Source absence from this bounded census is evidence for reservation, not proof of universal non-exposure.

Model pretraining exposure cannot be reconstructed. The defensible claim is procedural blinding in this task—not that a model or every investigator has never encountered public information about these sources.

## The remaining factual gate

Each investigator or adviser influencing the analysis must disclose relevant prior exposure using `author_access_declaration.md`. Unknown stays **unknown**; silence is not confirmation. If prior target-relevant exposure is disclosed, preserve it and review eligibility before any scientific unblinding. Any amended selection requires a new version and a documented reason; never replace a source because its results are unfavorable.

Until these declarations and the complete protocol are approved, the machine-readable flags remain:

- `cohort_is_certified_untouched: false`
- `author_signoff_received: false`
- `confirmatory_analysis_permitted: false`

The old local collection remains development-only. The forecast origin/horizon, timing/noise engine, strong baseline, causal features, tuning/scoring/uncertainty plan and external registration remain unfinished. No held-out comparison has been run.

## Custody rule from now on

Do not open candidate measurements, full-span fitted parameters, source-specific residual/noise plots, or new predictive/QSTF results while designing the study. Develop and validate on the existing development set or mocks. A designated custodian should handle eventual candidate retrieval and outcome masking, with every access appended to the ledger. Do not call the current records cryptographically enforced blinding or independent external timestamping: they are local, hash-linked audit records.
