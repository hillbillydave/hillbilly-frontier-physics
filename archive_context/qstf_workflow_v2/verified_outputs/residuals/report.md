# QSTF residual workflow: generated report

**Status:** exploratory software-reproduction run; not a held-out predictive test or measured physical time dilation.

- Input residual exports: 136; averaged rows: 20235; full rows: 676472.
- Baseline source/field summaries: 91. Sensitivity summaries: 728. Candidate-window rows: 0.
- Full and averaged products overlap. Provided-white columns are processing variants, not independent sources.
- Only epoch-averaged residuals are integrated; full files are inventoried and optionally searched, never pooled into the averaged integral.
- Residual/uncertainty columns are microseconds, converted to seconds. Integration uses elapsed seconds; numerical MJD is not newly converted between time scales.
- Centered time-distance Hann smoothing renormalizes each observed boundary window. Quadrature is trapezoidal interpolation of sampled weights, not nonlinear interpolation of a continuous S.
- Equal-time raw rows contribute to smoothing. Equal-time smoothed S values must agree to relative tolerance 1e-12 before quadrature deduplication; otherwise the run fails.
- Missing intervals are handled only by the explicit full-span and max-gap diagnostics. No signal through an unobserved gap is established.
- Frequency and uncertainty must be finite/positive; chi2 finite/nonnegative. Every active residual row must match its declared header schema.

## Exact configuration

```json
{
  "baseline": {
    "added_boost": 0.0,
    "floor": 1e-12,
    "halfwidth_days": 90.0
  },
  "candidate_window_mjd": [
    56312.4,
    56312.9
  ],
  "max_gap_days": 90.0,
  "reference": 1e-06,
  "settings": [
    {
      "added_boost": 0.0,
      "floor": 1e-12,
      "halfwidth_days": 30.0
    },
    {
      "added_boost": 9.0,
      "floor": 1e-12,
      "halfwidth_days": 30.0
    },
    {
      "added_boost": 0.0,
      "floor": 1e-12,
      "halfwidth_days": 90.0
    },
    {
      "added_boost": 9.0,
      "floor": 1e-12,
      "halfwidth_days": 90.0
    },
    {
      "added_boost": 0.0,
      "floor": 1e-09,
      "halfwidth_days": 90.0
    },
    {
      "added_boost": 0.0,
      "floor": 1e-08,
      "halfwidth_days": 90.0
    },
    {
      "added_boost": 0.0,
      "floor": 1e-12,
      "halfwidth_days": 180.0
    },
    {
      "added_boost": 9.0,
      "floor": 1e-12,
      "halfwidth_days": 180.0
    }
  ],
  "threshold": 1e-06,
  "width": 2e-07
}
```

## Validation boundary

Parsing/export/report integrity is not a timing-model fit, calibrated noise model, false-alarm estimate, physical clock measurement or predictive advantage.
report.md and CSV outputs are deterministic for fixed input bytes/configuration/environment. Only the manifest execution timestamp changes across identical runs.
Source/configuration hashes, complete code identity and exported-file hashes are in manifest.json. Errors abort before the output directory is published.
