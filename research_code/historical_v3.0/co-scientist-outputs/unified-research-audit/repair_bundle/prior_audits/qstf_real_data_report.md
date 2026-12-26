# QSTF: first analysis of the uploaded NANOGrav residuals

**Date:** 17 November 2026. **Status:** exploratory real-residual calculation using the corrected statistic; not a reproduction of the original paper, a new timing fit, or physical validation.

## Main findings

- **Data received:** 68 pulsars, each with an epoch-averaged and full narrowband export (136 files). The files contain 20,235 averaged rows and 676,472 full TOA rows. These products overlap and are not independent datasets.
- **Real-data execution:** finite baseline QSTF summaries were produced for all 68 pulsars, plus the supplied white-residual column for 23 pulsars. No numeric input rows were discarded.
- **Baseline range:** un-whitened ratios range from 0.129581 to 11.7419, with median 2.62174, under the declared exploratory settings below. Values are constructed summaries, not measured physical dilation factors.
- **Gap exposure:** the fraction of retained span in intervals longer than 90 days has a median of 19.3161% and maximum of 66.9115%. Integrals bridging those gaps depend on interpolation.
- **Candidate window:** 0 full-export rows from 0 pulsars lie in MJD 56312.4–56312.9. The stated event window therefore cannot be reconstructed from these supplied full residual exports. This does not exclude a different release, source, or intended interval.

## What was actually calculated

The supplied README was used to parse each schema. Full exports have six columns without a white-residual column and seven with it. Averaged exports have four or five columns. Residual and uncertainty values are in **microseconds**, converted to seconds for the statistic. The residual column is not confused with the uncertainty or chi-squared columns. The full-file backend flag combines backend and receiver.

### Primary analysis unit

One summary per pulsar uses the complete supplied epoch-averaged product. This is deliberately **not** one summary per individual TOA or backend. Averaged files have no backend flag, and a full export contains multiple channel measurements per epoch; the full products were inventoried and searched for the candidate interval, not fed directly into the same pooled QSTF integral. No backend attribution was inferred from the filenames.

### Explicit exploratory settings

| Choice | Setting |
|---|---|
| Residual field | Un-whitened post-fit residual, primary; provided white-residual column, separate sensitivity |
| Smoothing | Time-distance Hann, half-width 90 days (180-day total support), normalized independently at each sample |
| Kernel | K(delta t) = 0.5[1 + cos(pi delta t / h)] for abs(delta t) < h; zero outside; normalize over available rows |
| Row weighting | Equal row weights before the time kernel; no uncertainty weighting, clipping, resampling, or refitting |
| Boundary behavior | Renormalized partial windows; no padding |
| Reference S_ref | 1 microsecond, shared across all sources |
| Added boost a | 0 primary; 9 sensitivity |
| Quiet threshold / width | S_q = 1 microsecond; w = 0.2 microsecond |
| Denominator floor | 10^-12 seconds primary; 10^-9 and 10^-8 seconds sensitivity |
| Integration | Trapezoid of sampled weights in actual elapsed time; primary bridges all gaps |
| Time scale | Numerical MJD as exported; a specific UTC/TT/TDB label is not established by the supplied README |
| Alternative gap summary | Exclude intervals longer than 90 days; report supported duration and ratios divided by support and by full span separately |
| Window sensitivity | Half-widths 30, 90, and 180 days |

The physical-time kernel is an explicit operational choice for irregular sampling, not the historical code recovered from the paper. The same 90-day setting is not necessarily suitable for every source. Closely spaced multiband averaged rows contribute separately to smoothing, so sampling density can affect results. Exact duplicate MJDs have identical smoothed values and are collapsed for quadrature only. Numerical MJDs are sorted, and elapsed spans use 86,400 seconds per day without a new time-scale conversion.

## Highest primary ratios

Ranks are descriptive and parameter-dependent. No anomaly threshold, detection significance, or physical interpretation is assigned.

| Pulsar | r_Q | T_Q (years of 365.25 days) | Span (years) | Median abs residual (microseconds) | Span in gaps >90 d |
|---|---:|---:|---:|---:|---:|
| J2043+1711 | 11.7419 | 106.278 | 9.05117 | 0.058935 | 17.6% |
| J2017+0603 | 7.49504 | 62.3957 | 8.32493 | 0.068226 | 19.4% |
| J1741+1351 | 7.08744 | 78.0635 | 11.0143 | 0.127769 | 26% |
| J1730-2304 | 6.73147 | 23.1761 | 3.44294 | 0.130286 | 11.7% |
| J1909-3744 | 6.53625 | 101.262 | 15.4924 | 0.277967 | 13.4% |
| J2010-1323 | 5.69151 | 59.956 | 10.5343 | 0.162806 | 0% |
| J1713+0747 | 5.17306 | 80.41 | 15.544 | 0.167912 | 2.7% |
| J1640+2224 | 5.1397 | 79.513 | 15.4704 | 0.0875588 | 32.8% |
| J0557+1551 | 5.01765 | 22.906 | 4.56508 | 0.19326 | 34.8% |
| J2317+1439 | 5.01505 | 78.4619 | 15.6453 | 0.128064 | 31.8% |

T_Q is the time-valued integral of a chosen weight, not a separately measured number of elapsed physical years. Multiplying S_ref alone rescales every listed r_Q and T_Q.

## Sensitivity findings

- **Smoothing window:** across 30/90/180-day half-widths, primary-field ratios span 0.538368–6.38317 times each source’s 90-day value. This is a descriptive range over specified settings, not an uncertainty interval.
- **Floor:** at the 90-day half-width, the tested floor changes yield 0.840951–1 times baseline across sources. The primary floor was active at 0 of 68 primary source summaries.
- **Provided white residuals:** for 23 paired pulsars, the white-column/un-whitened ratio quotient has median 1.8158, minimum 1.17155, and maximum 31.6651. These are processing variants of the same sources, not independent confirmations.
- **Gap policy:** catalog fields distinguish full-span interpolation, short-interval support-normalized weighting, and support contributions divided by the original full span. Their denominators differ; do not compare them as identical estimands.

## Named sources and the orphan claim

- **J2322+2057** — baseline r_Q = 3.6024, span = 5.44717 years, median absolute residual = 0.216334 microseconds. This is a full-record summary, not a backend-window reconstruction.
- **B1937+21** — baseline r_Q = 0.310553, span = 15.8742 years, median absolute residual = 5.78675 microseconds. This is a full-record summary, not a backend-window reconstruction.
- **J1745+1017** — baseline r_Q = 0.129581, span = 4.54619 years, median absolute residual = 11.3101 microseconds. This is a full-record summary, not a backend-window reconstruction.
- **J2229+2643** — baseline r_Q = 2.87651, span = 7.02824 years, median absolute residual = 0.181469 microseconds. This is a full-record summary, not a backend-window reconstruction.

J1803+1358, another source named in the original manuscript, is not among the uploaded files. The candidate-window export lists **all** matching full-file rows and preserves pulsar, flag, frequency, and source data-row index. It is a search result, not a set of identified orphan events. The original ratio/duration/span triple remains inconsistent; no replacement candidate was selected by matching its desired coordinates.


## Validation and limitations

- **Parsing and integrity:** 136 files had a consistent, README-compatible column count and finite numeric cells. The headers agreed with the presence/absence of white residuals. Nonpositive supplied uncertainties: 0. Source hashes and input sort/duplicate diagnostics are in the inventory.
- **Coordinate identity:** maximum absolute difference between T_Q and ratio × span in baseline summaries is 0 seconds. All 91 baseline rows and 728 sensitivity rows have finite ratios, durations, and spans; their coordinate identities were checked. This identity is true by construction and is not external validation.
- **Independent cross-checks:** a separate direct weighted-sum implementation reproduced J2322+2057's baseline ratio as 3.602404387038087. A separate first-column-only scan confirmed zero full-export rows in the candidate interval; the nearest exported TOA to its midpoint was MJD 56312.284957534066 in J1024-0719, outside the interval.
- **Not independent full/averaged tests:** products come from the same timing data; no significance is gained by counting both as separate observations.
- **No comparison among data families:** all supplied products are narrowband. Modern backend flags do not turn a narrowband product into a wideband timing product. The original narrowband/wideband/EPTA hierarchy cannot be tested from these files alone.
- **No physical inference:** no calibrated noise-only false-alarm distribution, uncertainty propagation, timing-model refit, or physical proper-time measurement model was performed. A high QSTF ratio is not a discovery.
- **No clustering claim:** no four-species taxonomy or fifth-species identification was imposed or inferred.

## Bottom line and next step

The corrected statistic can now be evaluated on real exported residuals, with explicit preprocessing and sensitivity outputs. This establishes computational feasibility on this input collection, not the paper’s original conclusions.

To proceed, identify the intended orphan pulsar/backend and supply the original configuration or code. Wideband and EPTA exports are required for the original three-family comparison. A defensible detection analysis also needs an appropriate fitted noise model and matched observation selections; the previous synthetic white-noise exercise is not that model.

## Files and reproducibility

- `qstf_catalog.csv`: one baseline row per pulsar/residual field; ratios, durations, span, residual scale, coverage diagnostics, and processing fields.
- `qstf_sensitivity.csv`: one row per pulsar/residual field/window/boost/floor setting, including gap-policy alternatives.
- `source_inventory.csv`: one row per source file; schema, counts, time range, candidate-window counts, backend/receiver composition, and SHA-256.
- `candidate_window_records.csv`: full-export records in the stated numerical MJD interval; not an identified orphan sample.
- `qstf_observed_summary.png`: baseline scale dependence and paired processing sensitivity.

Run `python3 co-scientist-outputs/qstf-real-data/analyze_residuals.py` from the workspace root to reproduce these outputs. Source files are read-only.
