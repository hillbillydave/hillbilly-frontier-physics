# v4.7 publication-readiness revision

**Author and Framework Developer: David E. Blackwell**  
**ORCID:** 0009-0001-8447-9113  
**Edition date:** 20 November 2026  
**Disposition:** Substantial editorial, reference-identity and reproducibility repairs completed. **Not a complete submission-readiness certificate.** Frozen v4.6 is preserved.

## 1. Completed corrections

| Audit issue | v4.7 action | Remaining boundary |
|---|---|---|
| Funding placeholder | Added the author-confirmed statement: **“This work was self-funded by the author. No external funding or financial support was received.”** | Self-funding does not establish an absence of competing interests. |
| Disputed source identities | Retrieved nine deposited PDFs, verified their deposited MD5 checksums, recorded SHA-256 hashes, and inspected title pages. Reconciled title/version/order conflicts rather than blindly substituting catalog text. | Metadata and title-page checks are not a complete claim-support or historical-priority audit. |
| Misassigned ODIM-U versions | Matched the local v3.0 PDF byte-for-byte to deposited version DOI **10.5281/zenodo.18766134**, whose concept DOI is **10.5281/zenodo.17930969**. W09 now identifies that version; W10 identifies the reviewed local v3.5 without attaching that incorrect DOI. | No matching public version DOI has been verified for the local v3.5 text. |
| Duplicate source records | W04, W06 and W27 are explicitly inventory aliases of canonical W19, W16 and W09. | Aliases are retained for historical cross-reference, not counted as independent confirmation. |
| Missing established-method attribution | Added a quantum Pinsker source supporting the natural-log convention/constant, and maximum-entropy and contraction-principle references at their uses. | This is targeted attribution repair, not certification of originality for every framework construction. |
| Repetitive scope contracts | Compacted **186 contracts** through explicit parent inheritance, retaining all seven fields in all **275 contracts** and local exceptions. | The formal abstract contract remains; abstract prose was not rewritten. |
| Mathematical typesetting | Converted selected literal inline expressions, including Appendix O contraction iterations/error powers and the kernel fixture. Reflowed the long Green-function display into three aligned lines. | **Not every literal mathematical token in the manuscript has been converted.** Some remain, including prose in Appendix O.1 and Appendix G. |
| Discoverability | Replaced keywords with conventional, scope-accurate terms. | Target-venue keyword count/style remains to be checked. |
| Edition labeling | Updated the document builders and corrected a stale Word footer that still named v4.2. | Cross-platform pagination is not certified. |
| Reproducibility packaging | Supplied a six-suite verification supplement with expected reports, hashes and a comparison runner, plus a separate source-format build kit that does not need a sibling manuscript. | Existing dependencies were used for testing; no clean installation or public deposit is claimed. |

## 2. Important bibliography resolutions

- **W01:** the deposited title page lists Blackwell then Beardsley; that order is retained with a note about the reversed catalog order. This does not alter sole authorship of this monograph.
- **W09/W10/W27:** the v3.0/v3.5 crosswalk and version-versus-concept DOI are now explicit. W27 is a historical alias of W09, not another publication.
- **W12/W15/W16/W20:** deposited titles, versions or subtitles are retained and catalog conflicts disclosed. W16 includes “Superconductivity.”
- **W22:** the actual deposited title concerns quiet-scalar control on a four-dimensional ODIM–Foundry manifold; “Vehicle Bubble Engine” is identified as an earlier inventory alias.
- **W26:** the deposited file really is **Physics III / Moving Storm**. The catalog repeats Physics II incorrectly; substituting that catalog title would have misidentified the deposited text.
- **W14/W23/W28:** local title-page evidence is distinguished from unresolved public Academia access. W28 has the verified January 14, 2026 date and a same-title public v1.2 version; the uploaded and deposited PDFs are **not** byte-identical.

The companion provenance CSV has one row for each of the **40 labels**, separates prior metadata evidence from this revision’s title-page checks, and records the downloaded-file hashes where applicable. Legacy labels in the raw deposit-check JSON are the original audit labels: its W10 download is the deposited v3.0 file now cited under canonical W09. The CSV explains that crosswalk.

## 3. Scientific and protocol invariants

- Title/subtitle, abstract prose, sole-author attribution and ORCID are preserved.
- The central distinction remains **matter sector and interaction → physically constructed source operator → informational observable**. A supplied source, closure model, finite fixture or metric ansatz has not been promoted into a physical derivation.
- **Chapter 22, the preregistration template and the frontier register are byte-identical to v4.6.** The register retains its 104 rows and existing statuses.
- All **32 legacy numbered equations** are preserved. There are **373 display-math blocks**; only the declared Green-function display is reflowed.
- T4F/T5/T6/T7 are not declared physically completed. T8 remains unregistered. No held-out measurement bodies or outcomes were accessed, no empirical test was performed, and no new physical thresholds were chosen.

## 4. Verification and document checks

The existing six suites were rerun on the final source: **32 + 24 + 61 + 22 + 38 + 41 = 218 passing checks**. The verifier sources differ from v4.6 only in edition/report strings; fixture definitions, seeds and tolerances are unchanged. These are finite synthetic/structural checks, not global proof certification or empirical replication.

The limited verification ZIP was freshly extracted, its input hashes verified, and every suite rerun against the included expected reports. The runner compares numerical fields at relative and absolute tolerance **1e-8**, excluding date/environment keys only. These comparison tolerances are not new scientific thresholds.

The separate format kit was freshly extracted without a sibling manuscript and successfully rebuilt PDF, DOCX and TeX using installed dependencies. Its MathJax dependency was explicitly pointed at the existing sandbox installation. The optional full-schema validator was deliberately unavailable in this extraction test and was correctly recorded as **null**, not passed. This demonstrates removal of the sibling-source dependency, not a clean-install or cross-platform guarantee.

The delivered master documents have:

- **169 PDF pages**, versus 179 in v4.6;
- **1,132 native Word math objects**, including all **373 display equations**, versus 904 total objects in v4.6;
- successful local full Word-schema validation and no Pandoc math-conversion warnings;
- standalone TeX exported and parsed, **not compiled**.

Native-object counts prove conversion of delimited mathematics, not that every intended mathematical expression was correctly delimited.

## 5. Visual review: deliberately bounded

**20 of 169 pages** received targeted image review in this revision: **1, 14, 20, 43, 51, 57, 58, 61, 90, 91, 127, 130, 136, 159, 160, 165–169**. The final bibliography amendment changed page-content streams only on pages 167 and 169; both were reinspected. The current page ledger leaves **149 pages open**. Earlier v4.6 coverage is not transferred to the new pagination.

The reviewed Green-function display, declarations, corrected contraction expressions, references and inspected tables were readable without obvious clipping. Table 3 continues beyond page 136; its continuation is not thereby certified. Some literal inline notation remains. Word was structurally/schema checked, not given a full rendered-page visual audit. No complete proof, page-by-page or universal cross-reference sign-off is asserted.

## 6. Still required before calling this submission-ready

1. **Competing interests:** author confirmation. A “none” declaration cannot be inferred from self-funding.
2. **Release rights/license:** author choice for manuscript/software and review of third-party notices. The historical peaceful-use document is not silently applied to the new support packages.
3. **Actual availability:** approved versioned public deposit or a venue-agreed access mechanism, followed by retrieval/run testing. A private workspace ZIP is not a public release, and no new public software DOI has been invented.
4. **Remaining review:** finish the unreviewed pages/proofs, remaining literal notation, claim-to-primary-source attribution and historical-priority review. Unresolved preferred-title checks on other historical records remain bounded by the earlier audit.
5. **Venue-specific checks:** select the target journal/preprint destination and check length, abstract format, contact details, AI disclosure and citation requirements.

Open physical programs need not be falsely “completed” to submit a research-program monograph; they must remain accurately scoped. The present revision repairs identified editorial and software-support problems without inventing physical closure, empirical confirmation or author declarations.

## 7. Support package scope

The sibling `v4.7-supporting-materials` folder holds the **limited verification supplement**, **source-format build kit** and a compact **revision evidence bundle**. No new full research-program archive is supplied. The evidence bundle contains QA records, provenance, current review coverage, metadata and the source diff, not a redistributed library of downloaded papers. Rebuild scripts are in the format kit; the final Markdown, not the historical reconstruction script, is the supported build input.
