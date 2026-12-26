# v4.8 limited verification supplement

**Author and Framework Developer: David E. Blackwell.** Read RIGHTS_NOTICE.md, the complete original IBPUL-X.1 PDF and license_review.md before reuse or redistribution. The author has selected the custom peaceful-use instrument for author-controlled contributions; third-party rights, prior permissions and unresolved legal/compatibility questions remain separate. This is not a claim of OSI-approved open-source licensing or legal clearance. No public deposit is claimed.

This bundle covers six finite synthetic/structural suites, **218 checks**, not the full historical program, global proof certification or empirical replication. No held-out measurement bodies/outcomes are included.

Manuscript SHA-256: `a4efb32980105429dd4e697dff673f23b3e5467b42b83d375023d2438427f62f`.

## Run

Extract the ZIP and keep the archive outside the extracted verification_supplement folder: the retained theorem suite checks for no root-level ZIP. Provide Python 3, NumPy and SciPy; observed versions are recorded. Run `python3 run_verification.py` in the extracted folder without Python optimization flags.

The runner verifies SHA-256 for all supplied input files, runs six suites, checks their counts and assertions, then compares reports with the expected JSON. Relative and absolute numerical comparison tolerances are 1e-8; only date/environment keys may differ. These are software reproducibility tolerances, not empirical decision thresholds. Inspect verification_run.json, regenerated reports and run_logs/.

Fresh extraction was tested using the installed sandbox dependencies, not a clean install, independent analyst or public retrieval. Scientific verifier definitions/seeds/tolerances are unchanged; only edition/report strings changed from v4.7. Format builders are in the separate source-format kit.
