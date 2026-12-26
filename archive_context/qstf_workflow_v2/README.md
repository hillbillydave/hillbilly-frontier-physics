# QSTF supported workflow v2 release

Start with closure_report.md. This is a scoped software repair and local Git
freeze, NOT a preregistered predictive test, physical-clock measurement or full
timing-engine implementation. next_test_gate.md records the remaining study gates.

The clean source commit is recorded in software_freeze.json. Source-only files
are under software/. The Git bundle preserves the actual history. To restore a
frozen checkout from the directory containing this extracted archive:

 git clone qstf_workflow_v2/qstf_workflow_v2.bundle restored_qstf_software
 python3 restored_qstf_software/qstf_cli.py self-test

No original input files are included. The workspace already holds them under
uploads/ and uploads/wideband/par/. Exact input hashes are in each run manifest.
For actual-input reruns from the workspace root, choose NEW output directories:

 python3 restored_qstf_software/qstf_cli.py analyze --input-dir uploads --config restored_qstf_software/legacy_reproduction.json --output co-scientist-outputs/qstf_rerun_residuals --require-frozen
 python3 restored_qstf_software/qstf_cli.py inspect-wideband --input-dir uploads --par-dir uploads/wideband/par --output co-scientist-outputs/qstf_rerun_wideband --require-frozen

Python, NumPy and SciPy are needed; Git is needed for frozen-checkout identity.
Pinned tested package versions are in software/requirements.txt. No timing-engine
installation, ephemeris/clock download or external dataset access is performed.

verified_outputs/ contains one of the two matching actual-input executions:
- residuals/: four CSVs, generated report and complete run manifest.
- wideband/: timing-input inventory, all active/commented metadata rows, generated
  report and complete run manifest. TOA uncertainty is NOT a residual.

CSV/report files reproduced byte-for-byte between executions; only manifest UTC
timestamps intentionally vary. Generated metadata remain overlapping observations,
not independent samples. verification/ratio_comparison_728.csv records every old
and repaired ratio; the prior reference CSV is preserved alongside it. Logs show
76 tests in the original and portable restored checkouts. The archived development
harness records the original workspace/staging context; use the commands above
for portable reruns rather than assuming its temporary paths still exist.

Legacy prototypes and raw input files were left unchanged. This software is an
isolated replacement for supported formats, not recovered original-author code.
Existing source/data rights and scientific authorship remain unchanged. No public
repository/Zenodo deposit, contributor approval, or legal opinion is implied.

SHA256SUMS covers every archived file except itself.
