# Wideband timing inputs: readiness and candidate-window check

**Date:** 17 November 2026. **Status:** input verification only. No wideband timing residuals or wideband QSTF ratios have been calculated.

## What is now available

- **Timing files:** 76 top-level wideband `.tim` files, covering 68 nominal pulsars plus 8 telescope-specific variants. The 76 files in `uploads/wideband/tim/` are byte-identical copies and were not counted again.
- **Timing models:** 76 unambiguous same-source-label `.par` associations were found in `uploads/wideband/par/`; these are available in the workspace even though this message listed only `.tim` attachments.
- **Primary-source counts:** 20,290 uncommented TOA lines and 5,580 commented TOA lines across the 68 main files. Telescope-specific variants overlap the main sources and are not independent pulsars.
- **File-level diagnostics:** 76 of 76 associated models have NTOA equal to the corresponding uncommented TOA count. This is a consistency check, not proof of full model/data compatibility.
- **Wideband information:** 24,057 of 24,057 uncommented lines across all file variants carry both `-pp_dm` and `-pp_dme` flags. Counts including variants must not be treated as unique observations.

## Important distinction from the narrowband residual exports

The `.tim` columns describe profile/observation identifier, frequency, arrival MJD, TOA uncertainty, observatory, and flags. **The uncertainty column is not a timing residual.** The `-pp_dm` flag is a simultaneous dispersion-measure estimate, also not a timing residual. QSTF cannot be calculated honestly by substituting either value for R(t).

The provided README recommends PINT for use of the wideband TOA and DM information. The associated parameter file supplies the timing model needed to calculate residuals. Its ephemeris, observatory clock corrections, timing conventions, and selected observations must be respected. A fresh full fit is not automatically necessary to evaluate a supplied post-fit model, but model evaluation and any reproduction of fitting choices still require a working timing engine and its resources.

## Candidate-window result

The numerical interval **MJD 56312.4–56312.9** contains **0 uncommented** and **0 commented** TOA lines across these wideband files, counting file variants separately. This check uses the stated numerical interval directly; it does not convert the TOAs to another time scale.

No matching rows were found, including among commented lines. Together with the prior narrowband full-export search, the supplied records do not currently reproduce the orphan at its stated interval. This does not show that an event in another release or a different intended interval is impossible.

## Selection and model checks

- **Commented rows:** excluded from the active inventory; cut reasons were retained for inspection. Uncommented lines with `-cut`: 0. Selection is not inferred solely from a numeric MJD range.
- **Uncertainty validity:** nonpositive uncertainties in uncommented rows: 0. These remain TOA uncertainties, not QSTF input residuals.
- **Model dates:** 4 file/model associations use different date stamps. They are linked by source label for inspection only, not declared validated by filename. The inventory records both paths.
- **Timing directives:** 0 timing files contain uncommented non-TOA directives beyond the FORMAT line. Such directives require the timing engine rather than this metadata parser.
- **Configuration paths:** inspected YAML configuration includes original collaboration filesystem paths. Those paths are not assumed to exist here; the local final model and timing files must be wired explicitly. The J2322+2057 example specifies a wideband fitter, DE440 and BIPM2019.

## Why the wideband QSTF comparison has not been run

At inspection, **PINT, Astropy, and PINT_Pal are not installed** in this environment. No local `.bsp` ephemeris files or `README.clock` were found under `uploads/`; this does not rule out resources elsewhere or downloadable resources. The model inspected for J2322+2057 requests DE440 and TT(BIPM2019), with TDB model units.

The present blocker is therefore a configured pulsar-timing runtime and its resources, **not missing parameter files**. No residuals were fabricated and no TOA uncertainties were substituted. This step stops at the capability boundary rather than approximating pulsar timing with a simple subtraction.

## Next valid routes

1. **Preferred quick route:** provide wideband post-fit residual exports with their column/unit definitions. They can be analyzed using the same declared QSTF settings, with matched-pulsar and matched-epoch comparisons against narrowband.
2. **Timing-engine route:** configure PINT with the required ephemeris and clock resources, validate the supplied models and selected TOAs, and export model-evaluated residuals before calculating QSTF. Reproduce the original wideband fit separately if model evaluation does not agree with expected diagnostics.

Neither route supplies EPTA data; a three-family comparison still needs an EPTA input collection.

## Deliverables

- `wideband_input_inventory.csv`: one row per distinct top-level timing file, with TOA/comment counts, flags, timing model association, checksums, and candidate-window counts.
- `wideband_candidate_window.csv`: all matching wideband TOA lines, including commented/active status; header-only if the interval has no records.

Reproducibility: `python3 co-scientist-outputs/qstf-wideband/inspect_wideband.py` inventories the local inputs without changing them or calling a timing engine.
