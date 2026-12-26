# Next QSTF test — decision record, not a preregistration

**Status: NOT frozen, NOT externally registered, NOT executed.**

The local Git freeze covers software only. It must not be described as a preregistration of a scientific hypothesis. The preceding chat outlines do not identify a complete, externally registered protocol for this specific test.

## One proposed independent target

Use the **absolute timing residual at a future observation**, in seconds, evaluated against a timing solution frozen before that observation. This target is not T_Q, R_Q, a desired rank, a thresholded version of the predictor, or a future QSTF coordinate.

This is a candidate forecasting question: does adding pre-forecast QSTF-derived history information improve prediction beyond the same fitted timing/noise baseline? A positive result would show conditional predictive utility, not physical time dilation, a new pulsar species or gravity.

Do not substitute full-span post-fit residuals whose timing/noise fit used the proposed test observations. That would defeat the intended forecast boundary. Existing uploads can support transparently labeled retrospective development, but cannot be described as untouched confirmatory data merely by creating a new split.

## Required decisions before freezing the study

| Gate | Required artifact | Current state |
|---|---|---|
| Confirmatory cohort | Named sources, exact release/input hashes, outcome-access history and exclusion rules | 13-source PPTA-DR3 candidate manifest fixed; 26 input SHA-256 hashes and task-local access ledger complete. Investigator exposure declarations pending; NOT certified untouched |
| Forecast timing | Explicit forecast origin, horizon, epoch grouping and future observation selection | Not fixed |
| Timing solution | Per-source model/noise fit based only on pre-origin data; executable version, clocks and ephemerides | Not validated/configured for this test |
| Strong baseline | Specified fitted timing/noise forecast, including relevant white/red/chromatic effects and nuisance treatment | Not implemented or frozen |
| Added features | One locked QSTF configuration and causal history-only extractor; future-perturbation leakage tests | Numerical statistics available; causal extractor still required |
| Training/tuning | Data available for fitting, source/time split, hyperparameter search and stopping rules | Not fixed |
| Primary evaluation | One scoring rule, paired source/epoch aggregation, dependence-aware uncertainty and success/failure threshold; power/feasibility assessment | Not fixed |
| Registration | Complete protocol, code/data hashes and timestamped external registration before confirmatory outcome access | Not done |

The target above does not fill those fields by implication. Choosing arbitrary priors, horizons, baseline settings or a significance threshold now without a usable confirmatory dataset would not close the scientific gate.

## Cohort-selection update

The [cohort reservation and access record](../qstf-confirmatory-cohort-v1/cohort_selection.md) fixes an external, metadata-selected candidate cohort after excluding prior local source evidence. Opaque transfers computed file hashes without interpreting measurement values; byte access is explicitly logged. This is archival blinded-validation preparation, not newly acquired prospective observations. Author/collaborator exposure declarations, scientific eligibility and the remaining protocol gates are still required. The older release ZIP retains its original gate snapshot.

## Order of execution

1. Select the genuinely untouched cohort and establish the outcome-access history.
2. Validate the pre-origin timing/noise pipeline and causal feature construction on development data or mocks only.
3. Complete every protocol field, including null/negative-result reporting, and obtain author approval.
4. Freeze and externally register the protocol and analysis artifacts before inspecting confirmatory outcomes.
5. Run the single primary comparison once and report the prescribed result, including failure or inconclusive precision.

No held-out scores have been computed in this software release. Galaxy, atmosphere and material studies remain deferred; the original ODIM-U variation remains a separate open formal task.
