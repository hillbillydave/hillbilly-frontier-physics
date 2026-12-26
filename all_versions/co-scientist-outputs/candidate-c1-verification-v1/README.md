# Candidate C-1 verification v1 — synthetic/model calculations

**Author and Framework Developer: David E. Blackwell.** Read verification_report.md and corrected_specification.md first. The corrected scientific specification is proposed, not silently author-adopted. Computational inputs were fixed at **2026-11-20 05:00:34 UTC**, before first evaluation. This local record is not public preregistration or an independently certified timestamp.

## Reproduce

Provide Python 3, NumPy and SciPy; observed versions are in requirements-observed.txt. No installer runs automatically. Dependencies are separately provisioned and retain their own licenses.

Verify SHA256SUMS.json, then run `python3 scripts/run_verification.py` from the extracted root. The script checks the fixed input bytes/hash before evaluation, runs 185 finite checks and regenerates CSV/JSON reports. Do not use Python optimization flags that disable assertions. Changing the fixed inputs requires a new version/directory. The included original computational timestamp is retained on replay; verification_checks.json records the replay’s own execution time in UTC.

The expected/results.json file is a copy of this local run, not independent experimental ground truth. The archive was freshly extracted and re-executed using installed dependencies, with derived JSON compared at relative 1e-10 / absolute 1e-12 tolerances. These are computational tolerances, not physical or empirical acceptance thresholds. Clean installation, cross-platform execution and independent analyst replication were not tested.

## Files

- covariance_results.csv: 18 homogeneous/synthetic channel cases, including explicit signed coefficients, variances, geometric contamination and degeneracy flags.
- homogeneous_3L_results.csv / synthetic_3x3_results.csv: component versions of the same results.
- smearing_ranges.csv: finite-three-profile score ranges, not bounds over all spatial profiles.
- overdamped_results.csv: corrected two-regime bound/error summary.
- overdamped_timeseries.csv: 10,001 time points per regime, including t=0; model time is dimensionless, not a UTC clock.
- supplied_claims_comparison.csv: 61 comparisons; 51 static entries agree at quoted precision and 10 ODE entries do not.
- frozen_computational_inputs.json / computational_lock.json: fixed settings and UTC input hash record.
- results.json / verification_checks.json: detailed results and checks.
- corrected_specification.md / verification_report.md: scope, mathematical corrections and remaining author decision.

CSV empty numeric cells mean undefined, not zero; consult the degeneracy column. JSON uses null explicitly. Last-bit deviations such as retention 1+8e-15 are floating-point residuals and are not silently clipped. The true zero source and a nonzero source with zero projection are different cases.

## Boundaries and rights

The supplied 3x3 extension is verified as synthetic matrices, not a derived two-mode scalar-field stress compression. Its optional three-cell kernel interpretation is also synthetic. The separate scalar ODE is supplied, not derived from alignment. No state reconstruction, noncommuting entropy theorem, bath/action/gravity completion, empirical test, outcome access or public deposit is claimed. The base monograph is unchanged.

The author’s existing peaceful-use instrument IBPUL-X.1 and the v4.8.1 rights notice are included unchanged under licensing_context/ for context. No license amendment, new signature, blanket third-party relicense, legal clearance or public-release authorization is supplied. The prior notice’s edition-specific description remains historical context, not a newly executed contract. Dependencies are not vendored in this archive.
