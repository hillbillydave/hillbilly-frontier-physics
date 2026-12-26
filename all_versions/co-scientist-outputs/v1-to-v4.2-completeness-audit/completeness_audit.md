# v1 → v4.2 manuscript completeness audit

**Framework:** Hillbilly Frontier Physics Framework. **Author and Framework Developer:** David E. Blackwell, ORCID 0009-0001-8447-9113.  
**Audit prepared:** Academia Co-scientist, 19 November 2026. **Target:** working monograph v4.2.

## Verdict

**v4.2 is not a lossless consolidation of every located earlier draft.** Two explicit mathematical details printed in main-line v2.0–v2.3 disappear at the v2.3 → v3.0 transition and remain unprinted in v4.2: the derivative identity for the Gibbs projection gap and the three-level affine-chart counterexample coefficient. Their related general results remain, so these are missing explicit details, not evidence that the current Gibbs/closure results are false.

The positive preservation evidence is substantial: **all 35 display-math blocks in main-line v1.0 occur in v4.2 after whitespace normalization**, and **no historical bibliography identifier is missing** across the 13 located snapshots. However, these checks do **not** establish preservation of every inline equation, sentence, table cell, source-file path, or scientific qualification. The inline affine-chart example is precisely an omission a display-only check would miss.

**No manuscript was changed. No new ZIP was created. No measurement bodies or held-out outcomes were opened.**

## 1. Documentary scope contract

- **Assumptions:** the located Markdown snapshots and the two named historical archive manuscript members are the available documentary record; no undocumented release is invented.
- **Definitions:** “main line” means the full working-paper/monograph editions 1.0–4.2; “antecedent” means the separate earlier unified-synthesis v1/v1.1 series. “Retained literally” below means whitespace-normalized text, not byte identity or semantic certification.
- **Statement to test:** whether earlier manuscript content can be certified as wholly present in v4.2.
- **Evidence/method:** source hashes, block inventory, exact normalized comparisons, retrieved comparison candidates, manual reading of the main-line prose/table exceptions and equation reconciliation. Similarity is only a retrieval aid.
- **Success criterion:** a traceable disposition for known substantive differences and an explicit boundary on what has and has not been verified.
- **Failure criterion:** treating a changed heading as missing science, a fuzzy candidate as equivalence, an archived item as current manuscript content, or a software check as physical confirmation.
- **Current status:** lossless-preservation claim rejected by confirmed counterexamples. This is a documentary audit, not a theorem-completion or empirical-validation result. T1–T8, HA1–HA7, F1–F12 and empirical gates remain separate and unchanged.

## 2. Which “v1” and which editions?

**Eleven main-line editions were located:** v1.0, v2.0, v2.1, v2.2, v2.3, v3.0, v3.1, v3.2, v4.0, v4.1, v4.2. Main-line v1.0 is `research-program-paper-2026-11-17/research_program_paper.md` under `co-scientist-outputs/`.

**Two earlier synthesis snapshots were also compared:** the baseline manuscript inside `unified-research-audit/unified_repair_bundle.zip`, and synthesis v1.1 at `unified-research-audit/unified_manuscript.md`. These are not missing intermediate full-paper versions. The v1 designation is supported by the identical `baseline_v1` member in the v1.1 archive. The current synthesis v1.1 is byte-identical to its archived v1.1 member. Both identities were checked without opening unrelated archive payloads.

No separate main-line v1.1–v1.9 manuscript was located. This is a statement about the available record, not proof that no such draft ever existed. Every located source and its SHA-256 appears in the inventory.

| Main-line edition | Lines | Display blocks | Reference IDs |
|---|---:|---:|---:|
| 1.0 | 768 | 35 | 35 |
| 2.0 | 2,561 | 187 | 37 |
| 2.1 | 2,570 | 187 | 37 |
| 2.2 | 2,595 | 187 | 37 |
| 2.3 | 2,608 | 187 | 37 |
| 3.0 | 2,759 | 204 | 37 |
| 3.1 | 2,935 | 221 | 37 |
| 3.2 | 3,138 | 226 | 37 |
| 4.0 | 3,337 | 244 | 37 |
| 4.1 | 4,376 | 274 | 37 |
| 4.2 | 4,809 | 308 | 37 |

Counts are Markdown structure, not measures of scientific completeness. Display blocks can contain multiple equations, and inline equations are not included in that column.

## 3. Confirmed main-line omissions

### M1. Gibbs projection-gap derivative identity

**Source unit:** U0695. **Historical locations:** 2.0 L1433–1436 (10.3. State reconstruction, attraction and prediction error are separate); 2.1 L1442–1445 (10.3. State reconstruction, attraction and prediction error are separate); 2.2 L1467–1470 (10.3. State reconstruction, attraction and prediction error are separate); 2.3 L1469–1472 (10.3. State reconstruction, attraction and prediction error are separate).

The omitted display is

$$
\dot\Delta=\operatorname{Tr}\{\mathcal L_J[\rho]
(\log\rho-\log\rho_*)\}.
$$

Current context: 6.7. Observable closure, state reconstruction and attraction [v4.2 L594], with the Gibbs projection/decomposition in §§6.1–6.2. The family-preservation discussion survives, but this explicit derivative diagnostic does not. It is already absent in v3.0 and remains absent in all located later main-line editions.

**Restoration condition:** fixed K and reference σ, an interior Gibbs projection, differentiable full-rank trajectories, and the stated generator dynamics. The identity alone has no sign: it must not be restored as an unconditional monotonicity claim. Moving references/K require their own derivative terms.

### M2. Three-level affine-chart counterexample

**Source unit:** U0681. **Historical locations:** 2.0 L1394–1394 (10.1. Exact Gibbs information projection); 2.1 L1403–1403 (10.1. Exact Gibbs information projection); 2.2 L1428–1428 (10.1. Exact Gibbs information projection); 2.3 L1430–1430 (10.1. Exact Gibbs information projection).

For K=diag(0,1,2), p=diag σ, the old paragraph explicitly specifies

$$
e=\operatorname{diag}(1,-2,1)/C,\qquad
C^2=1/p_0+4/p_1+1/p_2,
\qquad
\partial_\xi D(\phi,0)=-\frac{\phi^2}{vC}+O(\phi^3).
$$

This example and coefficient are not printed in v4.2. The general Gibbs fixed-energy minimization/decomposition survives in §§6.1–6.2; qubit affine-chart cautions elsewhere do not reproduce this N=3 example. Its removal also first occurs in the v2.3 → v3.0 transition.

**Why it matters:** reference-point Fisher orthogonality does not make an affine line a finite-displacement entropy minimizer. A squared transverse-error estimate about the wrong affine line cannot simply be inferred from that orthogonality. The retained Gibbs projection is the repair, but the explicit counterexample usefully explains its necessity.

## 4. Earlier-synthesis details: retained construction versus unprinted interface

These findings belong to the separate antecedent series, not to an invented main-line v1.1. They do not establish new physical links.

| Item | Historical evidence | v4.2 disposition |
|---|---|---|
| First-order covariance propagation | Synthesis v1.1 Eq. B5, U2162 | The two explicit delta-method formulas are not printed. H.7 retains module-specific uncertainty analysis, which is not the same general interface statement. |
| Optional geometric-duration substitution | Synthesis v1.1 Eq. B3, U2156 | §2.3 keeps S_geo=t_*ψ(d_O); the full T_Q,geo integral is not printed. The residual statistic remains separate. This is not an alternative active pulsar endpoint. |
| General monotone lapse calibration family | Synthesis v1.1 Eq. B6, U2175 | K.1 retains the identity working choice N²=Π/E. The wider positive normalized monotone family is not explicitly printed. A model-family narrowing/condensation, not a derived gravity result. |
| Semidiscrete matrix ODE | Baseline Eq. 23, U2054 | G.3 retains M/H construction and the implicit step; the continuous-time matrix ODE is not separately displayed. |
| Full covariant radial host display | Synthesis v1.1 Eq. B7, U2191 | G.4 specifies the kinetic terms/potential in prose and prints the static reduction. The separate full-action display is condensed, not evidence of a lost gravity derivation. |
| Continuum radial dissipation | Synthesis v1.1 Eq. B7D, U2197 | Explicitly retained inline in G.4, with fixed source and boundary-work conditions. Not omitted merely because it ceased to be a display. |
| Dimensionless QSTF surface metric | Synthesis v1.1 Eq. 10, U2166 | Retained as components in F.2. Earlier unnormalized-span notation U2008 is superseded by u=s/s_*. |

**Boundary:** all 43 unique antecedent display exceptions were inspected and given equation-ledger dispositions. Antecedent prose/table differences have not been exhaustively reconciled clause by clause; unresolved ones are explicitly marked in the content ledger. Consequently, this report does not certify lossless semantic preservation of those antecedent texts either.

## 5. What survived, moved, or was deliberately superseded

- **v1.0 displayed mathematics:** all 35 blocks survive after whitespace normalization. This is a strong specific result, not an “all content survived” certificate.
- **References:** all historical R/D/W bibliography identifiers remain. Main-line v1.0 has 35; later main-line drafts have 37; each synthesis antecedent has 29. Identifier survival does not verify entry wording, link correctness, citation support or full-text inclusion.
- **Main-line equation differences:** 19 unique historical display blocks are not literal matches. One is M1; the others are explicitly reconciled in the equation ledger as rewritten/split/reformatted equations, revised source notation or organizational schematics. M2 was inline prose and is listed separately.
- **Core chapter moves:** measurement geometry → Chapter 2; signed geometry → 3; thermal/reduction results → 4–5 and A–B; Gibbs/observable closure → 6/E; source-dependent dynamics → 7; source selection → 8–12; QSTF → F; radial models → G; exploratory modules → H; cohort → 21/I; provenance → J; lapse/minimal scalar replacement → K. The crosswalk is a locator, not a proof of entire-section retention.
- **Historical software/results:** the actual-input QSTF counts/results remain in F.5; separate verification counts remain in J.2. They are not pooled into a new validation claim. The corpus and code were not rerun for this audit.
- **Old artifact map:** main-line v1.0 Appendix A table U0248 is not reprinted verbatim. J.3 provides the current module execution map. Detailed historical path records remain in v1.0/archive artifacts; an archive pointer is not the same thing as embedding the old table in v4.2.
- **Authorship:** historical pending/contributor-review narrative is superseded by sole Author and Framework Developer David E. Blackwell. Specific source credits and the Academia Co-scientist assistance disclosure remain distinct. Restoring obsolete authorship wording would be incorrect.
- **Old pulsar endpoint:** the earlier absolute-future-residual proposal is preserved as inactive historical Appendix L. The variance-only draft remains the sole active protocol; no registration, declarations, thresholds or outcomes are invented here.
- **Earlier “unvaried original action” status:** superseded by the later conditional original-action variation and weak-field branch in Appendix C, not silently counted as unchanged history.
- **Earlier synthesis numerical/status corrections:** actual terminal fields replace stale logged diagnostics; both records remain historical. Optional lapse/host assumptions, corrected Part II variations, external-source work and withdrawn indefinite-gradient minimum-energy claims must not be reverted for literal retention. The v1.1 errata is the documentary correction notice.

## 6. Matching evidence and review boundaries

The comparison contains **10,307 historical block occurrences**, deduplicated to **2,228 whitespace-normalized unique units** across the two series. **803** unique units are not literal matches: 287 headings, 426 prose blocks, 23 tables, 62 display blocks and 5 short structural blocks. Main-line-only exceptions comprise 19 displays, 254 headings, 242 prose blocks, 20 tables and 3 short structural blocks. These counts are not counts of omissions.

The 265 main-line nonheading/non-display exceptions were read as source exceptions. They are mostly rewritten summaries, metadata, classifications, qualifications or chapter moves. Their ledger status records the level of review rather than pretending each paraphrase has a formal equivalence proof. The 254 changed main-line headings are handled structurally, with literal child anchors where available and clearly weaker thematic locators otherwise.

| Historical main-line edition | Distinct source units | Literal normalized matches in v4.2 |
|---|---:|---:|
| 1.0 | 302 | 206 |
| 2.0 | 897 | 666 |
| 2.1 | 904 | 686 |
| 2.2 | 912 | 689 |
| 2.3 | 918 | 696 |
| 3.0 | 991 | 856 |
| 3.1 | 1050 | 910 |
| 3.2 | 1135 | 975 |
| 4.0 | 1207 | 1184 |
| 4.1 | 1429 | 1423 |

Do not interpret these ratios as percentages of scientific completeness. Long prose, short labels and repeated contracts are different-sized units; a reformulated theorem counts as nonliteral, and a retained label proves no theorem.

### Ledger conventions

- `retained_literal_whitespace_normalized`: source text survives as a block or substring after whitespace folding.
- `retained_reformulated` / `retained_reformatted`: curated equation reconciliation, with destination and reason.
- `rewritten_or_updated_text` / table equivalents: reviewed historical exception; thematic destination is not a clause-level certificate.
- `missing_explicit_*`: confirmed unprinted main-line detail, not just a failed fuzzy match.
- `condensed_*` / `narrowed_model_family`: an explicit historical expression is not reproduced in full; surviving components/working choice are stated.
- `superseded_*`: replaced notation, normalization or editorial/status narrative; not an instruction to revert it.
- `archived_provenance_not_reprinted`: old detail remains historically accessible but is not embedded verbatim in v4.2.
- `antecedent_text_difference_unresolved`: mechanical difference without an exhaustive semantic disposition. **Not automatically an omission.**

The fuzzy-candidate columns are named `NOT_VERIFIED`. They support inspection only and can point to the wrong topic. No equivalence or omission verdict is inferred from their scores.

## 7. Deliverables and recommended next step

- `version_inventory.csv`: all 13 snapshot paths, series, hashes and structure/reference counts.
- `content_ledger.csv`: all 2,228 unique historical units, full source text, every occurrence, automatic evidence, review level, dispositions and explicitly unverified retrieval candidates.
- `equation_ledger.csv`: all unique historical display blocks, plus the inline M2 example; source occurrences and curated differences.
- `section_crosswalk.csv`: historical headings, destination anchors and basis/limitations.
- `restoration_candidates.md`: exact candidate additions and safeguards, without editing the manuscript.

**Recommendation:** if v4.3 is authorized, restore M1 and M2 with their existing scope, optionally add the antecedent covariance interface as an approximation, and explicitly record whether the optional geometric-duration and generalized-lapse expressions are retained only as historical alternatives. Do not silently restore superseded claims or change the active empirical protocol.

## 8. Integrity and limits

The target Markdown SHA-256 before and after the audit is:

`64fb415b84eb4e6e7e0412a60339c238a05b9497501c6a19dd1f6a40439d79fe`

This audit does not validate PDF/Word/LaTeX rendering parity, prove every theorem, re-audit the 29 underlying source publications, certify every historical code/data payload, rerun scientific verifiers, inspect reserved data, or establish any physical prediction. Bibliography presence and archive membership are not manuscript inclusion. There is no retrospective preregistration or manufactured investigator declaration.

**Bottom line:** the available main-line history is now inventoried and compared with explicit counterexamples to lossless retention. v4.2 is a much larger current working synthesis, not a literal historical superset. The evidence supports targeted restoration, not an unqualified statement that “everything since v1 is in it.”
