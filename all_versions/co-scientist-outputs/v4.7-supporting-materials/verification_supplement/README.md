# v4.7 limited mathematical verification supplement

**Author and Framework Developer: David E. Blackwell.** AI assistance and source-specific credits are disclosed in the included manuscript.

This bundle reproduces six finite synthetic/structural suites: 32 + 24 + 61 + 22 + 38 + 41 = **218 checks**. It does not reproduce every historical computation, certify all proofs, derive a physical source or gravity model, or provide an empirical replication. No held-out measurements, outcomes or full historical program archive are included.

Manuscript SHA-256: `d1b3a7ea053386229f134d5c6550287221ad4a44f4cede89a70f026702933517`.

## Run

1. Extract the archive. Keep the ZIP **outside** the extracted `verification_supplement` folder: a retained suite checks for no root-level ZIP.
2. Provide Python 3, NumPy and SciPy. Observed versions are recorded, not a clean-install guarantee.
3. In the extracted folder run `python3 run_verification.py` without optimization flags.
4. Inspect `verification_run.json`, root JSON reports and `run_logs/`.

Before executing, the runner verifies every input SHA-256. It compares all reported checks/counts and numerical values against the included reports using relative and absolute tolerances of 1e-8; only keys named `date` and `environment` may differ. These are reproducibility tolerances, not empirical thresholds. The scripts themselves retain their existing seeds, numerical tolerances and fixture definitions; edition labels alone differ from v4.6.

A fresh-extraction execution was tested in the existing sandbox, not a clean dependency installation or independent analyst environment. Format builders are in a **separate** build kit.

**Public deposit, release license and author release approval remain pending.** No new public DOI is claimed.
