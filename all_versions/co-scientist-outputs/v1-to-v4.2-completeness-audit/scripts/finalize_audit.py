"""Publish documentary lineage evidence; never modify a manuscript or open measurement bodies.
Run audit_versions.py first. Similarity is deliberately NOT used as an equivalence verdict.
"""
from pathlib import Path
import csv,json,re,hashlib,zipfile,bisect
from collections import Counter
A=json.loads(Path('/tmp/hf-lineage-analysis.json').read_text())
OUT=Path('co-scientist-outputs/v1-to-v4.2-completeness-audit');OUT.mkdir(exist_ok=True,parents=True)
TP=Path(A['target']['path']);TEXT=TP.read_text();EXPECTED='64fb415b84eb4e6e7e0412a60339c238a05b9497501c6a19dd1f6a40439d79fe'
assert hashlib.sha256(TP.read_bytes()).hexdigest()==EXPECTED
units=A['unique_units'];byid={u['id']:u for u in units}
def norm(x):return re.sub(r'\s+',' ',x).strip()
def load(p):
 if '!' not in p:return Path(p).read_text()
 a,m=p.split('!',1)
 with zipfile.ZipFile(a) as z:return z.read(m).decode()
def series(v):return 'synthesis_antecedent' if v.startswith('antecedent') else 'main_monograph'
lines=TEXT.splitlines();heads=[]
for i,l in enumerate(lines,1):
 if re.match(r'^#{1,6} ',l):heads.append((i,l.lstrip('# ').strip()))
def section(prefix):
 matches=[(l,h) for l,h in heads if h.startswith(prefix)]
 if not matches:return ''
 l,h=matches[0];return f'{h} [v4.2 L{l}]'
def location(l):
 n=bisect.bisect_right([x[0] for x in heads],l)-1
 return f'{heads[max(n,0)][1]} [v4.2 L{l}]'
# Locate literal substrings using token offsets, without fuzzy retrieval.
tokens=list(re.finditer(r'\S+',TEXT));starts=[];offset=0
for m in tokens:starts.append(offset);offset+=len(m[0])+1
TN=' '.join(m[0] for m in tokens)
def literal_location(u):
 if u['target']:return location(u['target']['line'])
 j=TN.find(norm(u['text']))
 if j<0:return ''
 k=bisect.bisect_right(starts,j)-1
 return location(TEXT.count('\n',0,tokens[max(k,0)].start())+1)
# Curated equation reconciliation. Destination is a locator, not a physical claim.
math_map={
'U0678':('retained_reformulated','6.1.','Gibbs argmin now prints positivity and normalization constraints.'),
'U0680':('retained_reformulated','6.2.','Entropy decomposition is regrouped/split; also Appendix E.1.'),
'U0684':('retained_reformulated','6.3.','Adjoint decomposition retained; scalar evolution is printed separately.'),
'U0687':('retained_reformulated','6.4.','Residual coefficient and bound split across displays.'),
'U0690':('retained_reformatted','6.5.','Exact affine closure law; display punctuation/spacing changes.'),
'U0695':('missing_explicit_identity','6.7.','Derivative of the Gibbs projection gap is not printed; related preservation discussion remains.'),
'U0698':('retained_reformatted','6.6.','Same Gronwall response bound, boxed/reformatted.'),
'U0843':('retained_reformulated','6.2.','Entropy split retained, also Appendix E.1.'),
'U0845':('retained_reformulated','9.2.','Weak-static expansions regrouped with q=beta_T g_J notation.'),
'U0846':('retained_reformulated','9.2.','Same q-squared transverse term, combined display.'),
'U0848':('retained_reformulated','9.1.','Limiting ratio retained with covariance definitions and the expansion in 9.2.'),
'U1066':('retained_reformulated','4.4.','Thermal response combined with the q_J expansion.'),
'U1072':('retained_reformatted','5.3.','Transverse ratio retained with changed spacing.'),
'U1179':('retained_reformulated','12.2.','Squared covariance bound and signed maximum replace equivalent norm bound.'),
'U1181':('retained_reformulated','12.2.','Signed optimizer retained with explicit identity-shift freedom.'),
'U1251':('organizational_text_recast','Part III.','Boxed textual frontier is prose, not an independent equation.'),
'U1318':('schematic_chain_recast','25.4.','Schematic arrows combined; typed source construction is Chapter 12.'),
'U1320':('schematic_chain_recast','25.4.','Schematic arrows combined; not a missing theorem.'),
'U1588':('superseded_notation','12.','Untyped source-functional schematic replaced by explicitly typed pipeline.'),
}
for uid,prefix,note in [
('U1978','2.1.','Measurement channel integral; tags/spacing changed.'),('U1980','2.1.','Fisher integral written as expectation; H renamed I.'),('U1983','2.1.','Bernoulli information; H renamed I.'),('U1987','2.2.','Relative entropy; tags/line wrapping changed.'),('U1993','2.2.','Metric pullback retained with W notation.'),('U1995','2.2.','Full Hessian chain rule retained.'),('U2001','F.1.','Boost function combined with weight; domain stated in prose.'),('U2002','F.1.','Definitions split across displays.'),('U2006','F.2.','T_Q=R_Q s is inline, not a separate display.'),('U2014','K.1.','ADM metric retained.'),('U2016','K.1.','Proper-time formula retained with roman subscripts.'),('U2018','K.1.','Identity lapse postulate is inline with positivity/units conditions.'),('U2025','K.2.','Replacement scalar action retained; contracted derivative notation.'),('U2027','K.2.','Scalar stress tensor retained.'),('U2028','K.2.','Scalar equation retained.'),('U2034','G.1.','Part II action retained.'),('U2036','G.1.','Capacity variation retained.'),('U2037','G.1.','Expansion/material variations retained.'),('U2044','G.2.','Radial functional retained.'),('U2046','G.2.','Fixed-source gradient flow retained.'),('U2052','G.3.','Shell weights retained inline.'),('U2056','G.3.','Implicit update retained.'),('U2058','G.3.','Discrete energy identity retained.'),('U2074','H.3.','Oscillator action retained.'),('U2082','H.4.','Constants and outputs split into two displays.'),('U2084','H.4.','Material inverse retained.'),('U2150','2.1.','Notation identity plus Fisher/feature interfaces retained in 2.1 and 2.2.'),('U2153','2.3.','Local distance formula retained.'),('U2159','2.3.','Gaussian mean example retained in prose, not a separate three-part display.'),('U2166','F.2.','Dimensionless metric printed as components; curvature separate.'),('U2170','F.3.','Rate-coordinate definition and first derivative retained.'),('U2171','F.3.','Second derivative chain rule retained.'),('U2194','G.4.','Static radial action retained.'),('U2197','G.4.','Continuum dissipation identity retained inline with fixed forcing/boundary conditions.'),('U2199','G.4.','External-source work term retained.'),('U2203','H.1.','Path length retained; pullback in 2.2; six features described in H.1.'),('U2213','H.4.','Named response-map shorthand replaced by explicit material algebra/prose.'),
]:math_map[uid]=('retained_reformulated',prefix,note)
math_map.update({
'U2008':('superseded_normalization','F.2.','Old unnormalized plotted-span metric replaced by explicit dimensionless coordinate u=s/s_*.'),
'U2054':('condensed_semidiscrete_construction','G.3.','H and M construction and implicit step retained; the continuous-time matrix ODE is not separately displayed. See also D.3.'),
'U2156':('condensed_optional_interface','2.3.','S_geo retained; full optional T_Q,geo substitution not printed. Not an active empirical endpoint.'),
'U2162':('missing_antecedent_covariance_formula','H.7.','First-order covariance/delta-method expressions not printed; module uncertainty analysis remains.'),
'U2175':('narrowed_model_family','K.1.','Identity lapse choice remains; general monotone calibration family is not explicitly printed.'),
'U2191':('condensed_host_action','G.4.','Full host action display replaced by kinetic/potential specification in prose plus its explicit static reduction.'),
})
# Topic locators are deliberately weak evidence, not claims of semantic equivalence.
def topic(h):
 s=h.lower()
 rules=[('artifact','J.3.'),('bibliograph','References'),('reference','References'),('provenance','J.'),('reproduc','J.'),('acknowledg','Acknowledg'),('authorship','Author'),('cohort','21.'),('qstf','F.'),('quiet scalar','F.'),('pulsar','22.'),('radial','G.'),('frontier ii','G.'),('shell','G.3.'),('collider','H.1.'),('cms','H.1.'),('material','H.4.'),('superconduct','H.4.'),('oscillator','H.3.'),('vehicle','H.3.'),('warp','H.3.'),('lapse','K.1.'),('scalar sector','K.2.'),('gravity','C.'),('gibbs','6.'),('adjoint','6.3.'),('grönwall','6.6.'),('gronwall','6.6.'),('projection gap','6.7.'),('observable','6.'),('many-state','6.'),('thermal','4.'),('t1','4.'),('t2','5.'),('t3','6.'),('t4','12.'),('t5','13.'),('t6','15.'),('t7','18.'),('t8','21.'),('source-dependent','7.'),('source-responsive','7.'),('source selection','8.'),('source','12.'),('measurement','2.'),('information geometry','2.'),('hessian','2.2.'),('relative entropy','2.2.'),('signed','3.'),('tangent','3.'),('limitations','25.'),('conclusion','25.'),('priority','25.3.'),('priorit','25.3.'),('abstract','Abstract'),('status','1.2.'),('scope','1.2.')]
 for needle,prefix in rules:
  if needle in s:return section(prefix)
 return ''
archive_detail={'U0248'}
def classify(u):
 auto=u['automatic'];o=u['occurrences'][0];is_main=any(series(x['version'])=='main_monograph' for x in u['occurrences'])
 if auto!='requires_review':return ('retained_literal_whitespace_normalized',literal_location(u),'Literal block/subsequence survives after whitespace folding. This is a textual, not scientific-validation, finding.','literal_match')
 if u['id']=='U0681':return ('missing_explicit_example',section('6.1.'),'Three-level affine-chart coefficient/example not printed; general Gibbs minimization remains.','manually_confirmed_omission')
 if u['id'] in math_map:
  d,p,n=math_map[u['id']];return d,section(p),n,'curated_equation_reconciliation'
 if u['id'] in archive_detail:return ('archived_provenance_not_reprinted',section('J.3.'),'Old detailed artifact-map table is not reproduced verbatim; current module execution map replaces it. Original table remains in v1.0.','manually_reviewed_historical_detail')
 text=u['text']
 if u['kind']=='heading':return ('heading_changed_or_reorganized',topic(o['heading']),'A changed heading is not evidence of missing scientific content. Locator is thematic only unless the section crosswalk supplies a literal child anchor.','structural_change')
 if not is_main:return ('antecedent_text_difference_unresolved',topic(o['heading']),'Not a literal match. Antecedent prose/table differences were not exhaustively reconciled clause by clause; no retention or omission verdict inferred from similarity.','mechanical_comparison_only')
 if ('final manuscript authorship' in text.lower() or 'authorship requires' in text.lower()):return ('superseded_authorship_narrative',section('Author'),'Pending/contributor-agreement narrative superseded by sole-author/framework-developer attribution; source credits remain. Do not restore old authorship wording.','reviewed_editorial_change')
 if re.search(r'^\*\*(Version|Status|Author|Working)',text):return ('superseded_front_matter',location(1),'Historical edition metadata replaced by current edition metadata.','reviewed_editorial_change')
 if u['kind']=='table':return ('rewritten_or_reorganized_table',topic(o['heading']),'Historical table reviewed as a literal exception. Updated status/classification/execution presentation is not a verbatim archival reproduction. Locator does not certify every cell.','reviewed_source_exception')
 return ('rewritten_or_updated_text',topic(o['heading']),'Source exception reviewed. The destination is a thematic locator, not a clause-by-clause equivalence certificate. Confirmed omissions are separately flagged.','reviewed_source_exception')
def writecsv(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Bibliography preservation is explicitly identifier-level, not correctness/entry identity.
refs_target=set(re.findall(r'^\*\*\[([RDW]\d+)\]\*\*',TEXT,re.M))
inventory=[];sources={}
for v in A['versions']:
 s=load(v['path']);sources[v['version']]=s
 refs=set(re.findall(r'^\*\*\[([RDW]\d+)\]\*\*',s,re.M))
 inventory.append(dict(series=series(v['version']),version=v['version'],role='target' if v['version']=='4.2' else 'historical',source=v['path'],sha256_utf8=v['sha256'],bytes=v['bytes'],lines=v['lines'],whitespace_items=v['whitespace_items'],headings=v['heading_count'],display_math_blocks=v['display_count'],reference_identifiers=len(refs),missing_reference_ids_in_v42=';'.join(sorted(refs-refs_target))))
writecsv('version_inventory.csv',inventory)
rows=[]
for u in units:
 d,dest,note,review=classify(u)
 rows.append(dict(unit_id=u['id'],kind=u['kind'],source_series=';'.join(sorted({series(o['version']) for o in u['occurrences']})),source_versions=';'.join(dict.fromkeys(o['version'] for o in u['occurrences'])),occurrence_count=len(u['occurrences']),source_locations_json=json.dumps(u['occurrences'],ensure_ascii=False),normalized_text_sha256=hashlib.sha256(norm(u['text']).encode()).hexdigest(),automatic_match=u['automatic'],disposition=d,review_level=review,target_locator=dest,disposition_note=note,source_text=u['text'],top_fuzzy_candidate_NOT_VERIFIED=u['candidates'][0]['heading'],top_fuzzy_candidate_line=u['candidates'][0]['line'],top_fuzzy_similarity=u['candidates'][0]['score']))
writecsv('content_ledger.csv',rows)
eqrows=[r for r in rows if r['kind']=='display_math' or r['unit_id']=='U0681'];writecsv('equation_ledger.csv',eqrows)
# Heading crosswalk: use literal substantive child blocks as anchors where possible.
occmap={}
for u in units:
 for o in u['occurrences']:occmap[(o['version'],o['line'])]=u
cross=[]
for v in A['versions']:
 if v['version']=='4.2':continue
 src=sources[v['version']].splitlines();hs=[(i+1,l) for i,l in enumerate(src) if re.match(r'^#{1,6} ',l)]
 for k,(start,h) in enumerate(hs):
  end=hs[k+1][0]-1 if k+1<len(hs) else len(src)
  own=occmap[(v['version'],start)];direct=literal_location(own) if own['automatic']!='requires_review' else ''
  children=[]
  for (ver,ln),u in occmap.items():
   if ver==v['version'] and start<ln<=end and u['automatic']!='requires_review' and u['kind'] not in ['heading','scope_contract','equation_label','short_structural'] and len(u['text'])>=60:children.append(u)
  children.sort(key=lambda x:len(x['text']),reverse=True)
  anchor=children[0] if children else None
  method='literal_heading' if direct else ('literal_child_anchor' if anchor else ('thematic_locator_only' if topic(h) else 'unresolved_structural_crosswalk'))
  dest=direct or (literal_location(anchor) if anchor else topic(h))
  cross.append(dict(series=series(v['version']),version=v['version'],source=v['path'],source_line=start,source_heading=h.lstrip('# '),destination_locator=dest,crosswalk_basis=method,anchor_unit=anchor['id'] if anchor else '',limitation='Heading/child anchor only; does not establish that the entire section is semantically lossless.'))
writecsv('section_crosswalk.csv',cross)
# Immutable archive identity checks, opening only the named manuscript members.
with zipfile.ZipFile('co-scientist-outputs/unified-research-audit/v1.1/unified_repair_v1.1.zip') as z:
 assert hashlib.sha256(z.read('unified_repair_v1.1/unified_manuscript.md')).hexdigest()==hashlib.sha256(sources['antecedent-1.1'].encode()).hexdigest()
 assert hashlib.sha256(z.read('unified_repair_v1.1/baseline_v1/unified_manuscript.md')).hexdigest()==hashlib.sha256(sources['antecedent-1.0'].encode()).hexdigest()
assert len(inventory)==13 and len(rows)==2228
assert sum(len(u['occurrences']) for u in units)==10307
assert {u['id'] for u in units if u['kind']=='display_math' and u['automatic']=='requires_review'}==set(math_map)
assert not any(x['missing_reference_ids_in_v42'] for x in inventory)
v1math=[u for u in units if u['kind']=='display_math' and any(o['version']=='1.0' for o in u['occurrences'])]
assert len(v1math)==35 and all(u['automatic']!='requires_review' for u in v1math)
assert len([u for u in units if u['kind']=='display_math' and u['automatic']=='requires_review' and any(series(o['version'])=='main_monograph' for o in u['occurrences'])])==19
assert len([r for r in rows if r['disposition']=='missing_explicit_identity'])==1
assert len([r for r in rows if r['disposition']=='missing_explicit_example'])==1
# Report location strings are generated from the fixed source records.
def loc(uid):
 u=byid[uid];return '; '.join(f"{o['version']} L{o['line']}–{o['end_line']} ({o['heading']})" for o in u['occurrences'])
def stats_main(v):
 us=[u for u in units if any(o['version']==v for o in u['occurrences'])]
 return len(us),sum(u['automatic']!='requires_review' for u in us)
version_table='\n'.join(f"| {x['version']} | {x['lines']:,} | {x['display_math_blocks']} | {x['reference_identifiers']} |" for x in inventory if x['series']=='main_monograph')
match_table='\n'.join(f"| {v} | {stats_main(v)[0]} | {stats_main(v)[1]} |" for v in ['1.0','2.0','2.1','2.2','2.3','3.0','3.1','3.2','4.0','4.1'])
report=f'''# v1 → v4.2 manuscript completeness audit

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
{version_table}

Counts are Markdown structure, not measures of scientific completeness. Display blocks can contain multiple equations, and inline equations are not included in that column.

## 3. Confirmed main-line omissions

### M1. Gibbs projection-gap derivative identity

**Source unit:** U0695. **Historical locations:** {loc('U0695')}.

The omitted display is

$$
\\dot\\Delta=\\operatorname{{Tr}}\\{{\\mathcal L_J[\\rho]
(\\log\\rho-\\log\\rho_*)\\}}.
$$

Current context: {section('6.7.')}, with the Gibbs projection/decomposition in §§6.1–6.2. The family-preservation discussion survives, but this explicit derivative diagnostic does not. It is already absent in v3.0 and remains absent in all located later main-line editions.

**Restoration condition:** fixed K and reference σ, an interior Gibbs projection, differentiable full-rank trajectories, and the stated generator dynamics. The identity alone has no sign: it must not be restored as an unconditional monotonicity claim. Moving references/K require their own derivative terms.

### M2. Three-level affine-chart counterexample

**Source unit:** U0681. **Historical locations:** {loc('U0681')}.

For K=diag(0,1,2), p=diag σ, the old paragraph explicitly specifies

$$
e=\\operatorname{{diag}}(1,-2,1)/C,\\qquad
C^2=1/p_0+4/p_1+1/p_2,
\\qquad
\\partial_\\xi D(\\phi,0)=-\\frac{{\\phi^2}}{{vC}}+O(\\phi^3).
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
{match_table}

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

`{EXPECTED}`

This audit does not validate PDF/Word/LaTeX rendering parity, prove every theorem, re-audit the 29 underlying source publications, certify every historical code/data payload, rerun scientific verifiers, inspect reserved data, or establish any physical prediction. Bibliography presence and archive membership are not manuscript inclusion. There is no retrospective preregistration or manufactured investigator declaration.

**Bottom line:** the available main-line history is now inventoried and compared with explicit counterexamples to lossless retention. v4.2 is a much larger current working synthesis, not a literal historical superset. The evidence supports targeted restoration, not an unqualified statement that “everything since v1 is in it.”
'''
(OUT/'completeness_audit.md').write_text(report)
restoration=r'''# Restoration candidates — no manuscript edits made

These are proposed documentary repairs, not new scientific results. Author and Framework Developer: David E. Blackwell. Keep current theorem statuses, source credits and Academia Co-scientist assistance disclosure.

## A. Main-line priority: restore the explicit Gibbs-gap identity

**Source:** content/equation ledger U0695, v2.0–v2.3 §10.3. **Suggested destination:** v4.2 §6.7, following the fixed-reference preservation discussion.

> For fixed K and σ, a differentiable full-rank trajectory satisfying ρ̇=ℒ_J[ρ], and an interior fixed-energy Gibbs projection ρ_*(φ), define Δ=D(ρ‖ρ_*). Then
>
> $$
> \dot\Delta=\operatorname{Tr}\{\mathcal L_J[\rho](\log\rho-\log\rho_*)\}.
> $$
>
> This identity does not by itself fix the sign of Δ̇. Any contraction or family-preservation conclusion requires the corresponding additional hypotheses. Moving K or reference protocols require additional terms.

The matched-energy and trace constraints cancel the derivative of the projection in this fixed-reference identity. Do not rewrite it as unconditional entropy monotonicity or a full state-reduction certificate.

## B. Main-line priority: restore the three-level affine-chart example

**Source:** U0681, v2.0–v2.3 §10.1. **Suggested destination:** immediately after v4.2 §6.2, or a short explanatory subsection before observable closure.

Use a positive Gibbs reference p=diag σ for K=diag(0,1,2), with μ=Σp_i k_i and v=Σp_i(k_i−μ)²>0. Let n_i=p_i(k_i−μ)/√v and

$$
e=\operatorname{diag}(1,-2,1)/C,
\qquad C^2=1/p_0+4/p_1+1/p_2.
$$

On the local positive affine chart ρ=diag p+φ diag n+ξe,

$$
\left.\partial_\xi D(\rho\Vert\sigma)\right|_{\xi=0}
=-\frac{\phi^2}{vC}+O(\phi^3).
$$

Here Tr e=Tr(Ke)=0 and reference Fisher orthogonality holds, but the finite-φ transverse derivative is nonzero. Hence an affine line generally is not the fixed-energy entropy minimizer. The Gibbs projection avoids this defect.

**Scope safeguard:** this is a local expansion in a full-rank positive domain, not a global affine-family theorem. Keep φ normalized consistently with the current modular-energy coordinate.

## C. Optional antecedent interface: covariance propagation

**Source:** synthesis v1.1 Eq. B5, U2162. **Suggested destination:** measurement/feature interface in Chapter 2, not the operator-covariance optimization theorem of Chapter 12.

For a declared differentiable feature map and sufficiently small input uncertainties, the first-order delta-method approximations are

$$
\Sigma_F\simeq J_F\Sigma_UJ_F^T,
\qquad
\operatorname{Var}(\ell)\simeq(\nabla_U\ell)^T\Sigma_U\nabla_U\ell.
$$

Specify the input covariance, linearization point and correlation assumptions. Do not present these as exact finite-error propagation identities or as empirical evidence that different modules share physical dynamics.

## D. Historical alternatives requiring an explicit editorial choice

1. **U2156, optional T_Q,geo integral:** the antecedent fully substituted a calibrated geometric statistic into the QSTF functional. Current §2.3 keeps S_geo and refuses automatic identification with measured residuals. If restored, label it an inactive optional construction requiring its own scale/map/calibration; do not replace the active variance-only pulsar endpoint or create a new registered test.
2. **U2175, generalized lapse family:** an optional positive monotone calibration N_O²=𝒩_O(f), 𝒩_O(1)=1, 𝒩′_O>0, was wider than the identity working choice now printed in K.1. If restored, distinguish the optional family from the chosen identity and from any derived field equation.
3. **U2054, semidiscrete ODE:** M ḟ=−Hf+b is not separately displayed in current G.3, although the matrix construction and backward-Euler update remain. A short explicit display is a readability restoration, not new numerical verification.
4. **U2191, full radial host action:** its kinetic/potential specification survives in prose and static reduction. Reprinting the full display is optional; retain fixed-background, lapse-variation and second-order-versus-gradient-flow distinctions.
5. **U0248, v1.0 artifact map:** preserve as a historical appendix/cross-reference only if a literal documentary superset is desired. Do not present old paths/counts as the current execution specification.

## Do not restore

- Obsolete pending/multi-author narrative in place of sole-author/framework-developer attribution.
- Stale terminal coefficients as current terminal fields.
- Unnormalized dimensional-span metric notation without the corrected dimensionless coordinate.
- Earlier rejected unconditional entropy/minimum-energy/physical-bridge claims.
- An inactive historical pulsar endpoint as an additional active endpoint.
- A declaration that all antecedent prose has already passed a clause-by-clause preservation audit.

No restoration has been applied; v4.2 and all historical drafts remain unchanged.
'''
(OUT/'restoration_candidates.md').write_text(restoration)
assert hashlib.sha256(TP.read_bytes()).hexdigest()==EXPECTED
print(json.dumps(dict(deliverables=6,inventory_rows=len(inventory),content_rows=len(rows),equation_rows=len(eqrows),crosswalk_rows=len(cross),dispositions=dict(Counter(r['disposition'] for r in rows)),v1_display_blocks_retained=len(v1math),target_unchanged=True),indent=2))
