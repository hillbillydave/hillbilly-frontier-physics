# v4.6 mathematical verification supplement

**Framework Author and Developer: David E. Blackwell.** Computational/editorial assistance is disclosed in the included manuscript. Framework labels do not transfer credit for established mathematical methods.

## Scope

This limited supplement reproduces six finite verification suites (32/24/61/22/38/41 checks), not the entire historical research program. It contains the frozen Markdown needed by structural tests, unmodified edition-local verification scripts and expected JSON reports. It does **not** contain reserved measurements, pulsar predictions, outcomes, personal declarations, the earlier full archive, manuscript-format builders or a physical validation study.

The manuscript SHA-256 is `66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2`.

## Running

1. Extract the archive. Keep the internal folder structure and keep the ZIP itself **outside** the extracted `verification_supplement` directory: the retained historical theorem suite checks that its own root has no ZIP.
2. Use a Python environment with NumPy and SciPy. The exact observed versions are in `environment_observed.json` and `requirements-observed.txt`. Package availability and compatibility on another platform have not been certified; no installer is run by this bundle.
3. From the extracted folder run `python3 run_verification.py` without Python optimization flags.
4. Inspect `verification_run.json`, the regenerated root-level reports and `run_logs/`.

The runner checks the input manifest before execution, runs each suite in a subprocess, checks all named assertions and counts, and compares reported numerical fields with the supplied reports using declared floating-point tolerances. Dates and recorded environment strings may differ. Numerical tolerance is a software reproducibility check, not an empirical significance criterion. This packaging test is software re-execution, not independent empirical replication.

## Limits and release work

The source-format builder is intentionally not included: its current implementation needs the sibling v4.5 source, Pandoc/Node/WeasyPrint and an environment-specific Word validator. Consequently this is a **verification supplement**, not a standalone PDF/DOCX build package or a complete reproduction of all historical results cited in the monograph.

**Not publicly deposited. License and release approval pending.** Before claiming public availability, the author must approve rights/licensing, upload a versioned release to an accessible repository, obtain its immutable URL/DOI and checksum, and test retrieval/run from that public release. Add an appropriate software citation then; no public DOI is invented here.
