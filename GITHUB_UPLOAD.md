# Upload the complete available test-code history to GitHub

**Prepared:** 2026-11-20 05:34:25 UTC

1. Download and extract `hillbilly_frontier_v1_to_v4.8.1_all_tests_github.zip`.
2. Use the extracted `hillbilly-frontier-all-tests-v4.8.1/` folder as your repository root. Keep hidden `.github/`, `.gitattributes` and `.gitignore` files.
3. Create an empty repository in your own GitHub account; choose visibility deliberately and do not select a replacement license. Rights/third-party clearance remains as documented.
4. Open a terminal in the extracted folder, replace YOUR_ACCOUNT/YOUR_REPOSITORY with the real location, and run:

```bash
python3 verify_repository.py
git init
git add .
git commit -m "Preserve available v1 through v4.8.1 test-code history"
git branch -M main
git remote add origin https://github.com/YOUR_ACCOUNT/YOUR_REPOSITORY.git
git push -u origin main
```

Use your own Git identity and GitHub authentication. No credentials or actual remote URL are supplied. For an existing repository, use its normal clone/branch workflow rather than overwriting history.

**Push the extracted contents, not the outer ZIP as a repository file.** The all-history ZIP is too large for ordinary per-file repository upload; it may be attached as a GitHub Release asset. Every extracted file is checked against the 100 MiB Git limit. Browser uploads may need batches; Git is recommended for the full tree and hidden files.

After upload, retrieve a fresh copy and run its integrity verifier. The current 218-check runner and supplemental Candidate C-1 185-check runner are documented in the root README; provision dependencies and use disposable copies. The included GitHub workflow verifies payload integrity only. No live GitHub execution or public retrieval has yet occurred.

The primary PDF is `paper/full_paper.pdf`, unchanged v4.8.1. Historical versions are labeled; supplemental Candidate C-1 code is not incorporated into the manuscript. Refer to FULL_HISTORY_SCOPE.md and provenance/version_test_inventory.csv for availability gaps and limits.
