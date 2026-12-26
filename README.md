# Hillbilly Frontier Physics Framework — full located test-code history

**Author and Framework Developer: David E. Blackwell**  
**Current monograph: v4.8.1, unchanged, 20 November 2026 UTC**  
**Full-history package prepared: 2026-11-20 05:34:25 UTC**

[Current full PDF](paper/full_paper.pdf) · [Version/test inventory](provenance/version_test_inventory.csv) · [Every code locator and hash](provenance/all_code_coverage.csv) · [Upload guide](GITHUB_UPLOAD.md)

## What this expanded package contains

- All **18 located main-line manuscript checkpoints**, v1.0, v2.0–v2.3, v3.0–v3.2, v4.0–v4.8 and v4.8.1, including each checkpoint's available scripts, notebooks, checks, section sources and documentary context. This does not invent unlocated v1.1–v1.9 main-line releases.
- All located loose research code from `co-scientist-outputs/` and `apps/`, plus code recovered from historical ZIP containers, with SHA-256 coverage of every discovered source-code content variant. The antecedent synthesis v1/v1.1 series and module-specific v1/v2 records remain distinct from manuscript version numbering.
- The prior full available v3.0 archive payload, preserved byte-for-byte in `research_code/historical_v3.0/`, including its original historical manifests and nested bundles.
- The unchanged current full paper and editable formats in `paper/`; portable current six-suite verification code in `verification/`; portable final-source manuscript builders in `manuscript_build/`.
- All available Candidate C-1 verification code as a **newer supplemental checkpoint only**, under `all_versions/co-scientist-outputs/candidate-c1-verification-v1/`. Its corrected specification is not adopted into v4.8.1. Inclusion of its code does not turn the synthetic 3x3 channels into a physical two-mode model.

## Repository organization

`all_versions/` preserves the workspace-relative `co-scientist-outputs/` and `apps/` structures. Earlier PDFs and claims there are historical, not the current paper. `archive_context/qstf_workflow_v2/` preserves the context of an archive-only historical verifier. `provenance/` records all version/code locations, hashes and scanned archive identities. ZIPs are not repeatedly nested as redundant full-program archives; their discovered code contents are covered by unpacked repository copies. Some historical packaging assemblers still require their original parent archives/environment and are not advertised as universally runnable.

The coverage claim is **all located code in the declared search scope**, not recovery of files that no longer exist. Three older apps have dependency records but no surviving UI source. No private/raw uploads, reserved held-out measurement bodies, installed dependencies or caches are newly imported. Historical programs that require original observational inputs still require them; no such inputs were downloaded or unblinded for packaging.

## Safe entry points

1. `python3 verify_repository.py` — standard-library checksum verification, no network/research execution.
2. `python3 verification/run_verification.py` — **218 current finite checks**, with NumPy/SciPy provided, without Python optimization flags. Run in a disposable extraction; see its README.
3. `python3 all_versions/co-scientist-outputs/candidate-c1-verification-v1/scripts/run_verification.py` — **185 separate supplemental checks**, with its included fixed settings and original UTC lock preserved. Its UTC replay record is new, not a retimestamped original lock.
4. For older independent component runs, follow the historical `README.md` and `reproduction_report.json` within `research_code/historical_v3.0/`. Historical runs are not all rerun or pooled into a new success total.
5. For final-format building, use the portable `manuscript_build/README.md`. Do not run historical `create_revision.py` or assembly scaffolds casually: some overwrite later source/renderer improvements.

Current/supplemental suites and fresh-extraction integrity were replayed using installed dependencies; clean installation, every old suite, long ensembles, missing raw-input calculations, original GPU work, independent replication and GitHub-hosted execution are not certified. The included workflow checks hashes only. Full scientific/manual review remains open: only 16/193 final-PDF pages were visually reviewed previously; 177 remain pending.

## Rights and release status

Read LICENSE.md, the unchanged original IBPUL-X.1 PDF, RIGHTS_NOTICE.md, THIRD_PARTY_NOTICES.md and license_review.md. This custom use-restricted material is **not represented as OSI-approved open source**. Packaging historical files does not relicense third-party/coauthor contributions, dependencies, datasets or earlier grants. Full file-level clearance remains incomplete. No X.2 amendment, new signature, public upload, repository URL, DOI or registration is invented.

All new packaging times are UTC. Historical source bytes and date conventions remain unchanged. Read `FULL_HISTORY_SCOPE.md` for the exact completeness boundary.
