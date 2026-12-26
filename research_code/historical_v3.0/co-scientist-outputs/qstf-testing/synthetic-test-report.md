# QSTF corrected specification — synthetic numerical tests

**Test date:** 17 November 2026. **Scope:** numerical verification and synthetic noise controls only; no real pulsar observations or physical proper-time model were tested.

## Summary: 26/26 checks passed

The prototype reproduces the analytic controls and expected invariances tested here. This is evidence that this implementation follows the selected equations in these cases—not evidence that QSTF measures physical time dilation or identifies a new source population.

## 1. Numerical implementation tested

- **Smoothing** — normalized centered Hann kernel, k = 8 for simulations (17 samples); valid windows only, discarding eight samples at each end. No padding, clipping, or timing-model fit.
- **Integration** — composite trapezoid of sampled weights using actual time spacings. Linear interpolation of the weights is implicit; this does not test integrating the nonlinear weight of a continuously interpolated S.
- **Integration support** — simulation span is the retained valid-window interval, not the full original 30-day input interval. No missing observations or gaps occur in the Monte Carlo runs. The separate irregular-time control does not validate a scientific gap model.
- **Parameters** — S_ref = 1 microsecond; S_q = 1 microsecond; w = 0.2 microsecond; added boost a = 0 or 9; epsilon = 10^-12 seconds unless varied explicitly. These are declared synthetic test settings, not recovered manuscript settings.
- **Implementation scope** — standalone Python prototype, not a comparison with the missing original QSTF code. Uses a numerically stable logistic function.

## 2. Analytic and defensive checks

The detailed CSV records kernel normalization and shape, constant-field analytic solutions, sign symmetry, monotonicity, the unamplified baseline, reference scaling, sigmoid extremes, floor behavior, invalid-input rejection, time ordering, quadrature convergence, the coordinate identity, and consistent unit conversion.

The analytic quadrature control S(t) = S_ref × (1 + t/1000 s), with a = 0, has exact T_Q = 1000 ln(2) seconds. Observed refinement orders were 1.999473, 1.999868, 1.999967; this tests the integration rule with supplied S, not smoothing accuracy on observational data.

## 3. Noise-only experiment

Generated 200 independent standard-Gaussian sequences (seed 20261117), each sampled at 2,049 equally spaced times over 30 days. For each trial, the same realization was multiplied by residual scales of 0.5, 1, and 2 microseconds. Each was smoothed and processed at a = 0 and a = 9. All data are synthetic; there is no gravitational signal, astrophysical population, or physical proper-time effect in this generator. White-noise residuals are an elementary control, not a calibrated PTA noise model.

| Added boost a | Synthetic residual sigma (microseconds) | Median r_Q | 2.5th percentile | 97.5th percentile |
|---:|---:|---:|---:|---:|
| 0 | 0.5 | 2.64693 | 2.56778 | 2.73791 |
| 0 | 1 | 1.32347 | 1.28389 | 1.36896 |
| 0 | 2 | 0.661733 | 0.641945 | 0.684478 |
| 9 | 0.5 | 25.3659 | 24.523 | 26.3047 |
| 9 | 1 | 10.1657 | 9.608 | 10.7919 |
| 9 | 2 | 1.57995 | 1.36983 | 1.83278 |

Percentiles are the central 95% spread across synthetic realizations, not confidence intervals on observed pulsars or calibrated detection thresholds. Trials are independent; the six scenarios within each trial are paired, not independent.

**Interpretation:** ordered groups arise from noise amplitude and the statistic alone. In the unamplified baseline, the ratios follow inverse scale exactly for these paired, inactive-floor inputs. This confirms a built-in dependence, not the manuscript’s historical dataset ranking. Turning off added boost does not remove that dependence.

## 4. Floor sensitivity stress test

An additional artificial series contains a central zero-residual plateau. It is a numerical stress case, not an observed event. The same series was processed at a = 0 with four floors.

| Floor epsilon (seconds) | r_Q |
|---:|---:|
| 1e-12 | 329233.23 |
| 1e-09 | 330.18136 |
| 1e-08 | 33.763846 |
| 1e-07 | 4.0054005 |

**Interpretation:** a positive floor makes the result finite but can set its magnitude when substantial quiet regions reach the floor. Thus a large ratio alone is not evidence of an astrophysical anomaly. This test does not establish that the original orphan or reported extremes were floor-driven.

## 5. What remains untested

- **Real observations** — NANOGrav/EPTA measurements, real backends, matched pulsars, the claimed ordering, and the orphan candidate.
- **Original implementation** — numerical equivalence to the unavailable code and its preprocessing.
- **Analysis choices** — observational window selection, realistic gaps, red/chromatic noise, timing-model fitting, reference calibration, clustering, and outlier false-alarm rates.
- **Physics** — a measurement model relating T_Q to physical proper time and an independent prediction that distinguishes it from known measurement effects.

## Next empirical step

Provide the original script/notebook and source timing files, or a provenance-documented residual table with pulsar, group_id, mjd, residual_s, and backend. The current uploads contain only the PDF. The synthetic tests can then become a baseline for a real-data reconstruction rather than a substitute for it.

## Reproducibility

The script `co-scientist-outputs/qstf-testing/run_synthetic_tests.py` generates this report and both CSV files. Run it from the workspace root with Python, NumPy, and SciPy. It does not fetch data or modify the manuscript.

Outputs: `test_results.csv` has one row per numerical check; `synthetic_scenarios.csv` has 1,200 paired white-noise scenario rows plus four floor-stress rows. No observational inference or significance p-value is reported.
