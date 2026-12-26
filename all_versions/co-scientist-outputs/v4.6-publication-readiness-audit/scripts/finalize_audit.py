"""Finish local structural and metadata ledgers; never alters the frozen manuscript."""
from pathlib import Path
import re, csv, json, hashlib, collections
from pypdf import PdfReader
ROOT=Path('co-scientist-outputs/v4.6-publication-readiness-audit')
MASTER=Path('co-scientist-outputs/full-program-paper-2026-11-20-v4.6')
s=(MASTER/'full_paper.md').read_text()
sha=hashlib.sha256((MASTER/'full_paper.md').read_bytes()).hexdigest()
assert sha=='66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2'
# Review comments are metadata comparisons, not full-text support/priority certification.
notes={
'R1':'Metadata identity consistent; source-content support and priority not certified.',
'R2':'OpenAlex W2027561650 independently confirms Lindblad, 1975, title, DOI, volume 40(2), pages 147-151; Crossref retrieval failure does not invalidate DOI. Source-content support not certified.',
'R3':'Registry short title is consistent; manuscript includes subtitle. Source-content support not certified.',
'R4':'Online 2020 versus issue 2021 is not a demonstrated error; manuscript explicitly specifies online publication. OpenAlex W3110946289 independently reports 2020. Source-content support not certified.',
'R5':'Metadata identity consistent; source-content support not certified.',
'R6':'Metadata identity consistent after HTML/typographic normalization; source-content support not certified.',
'D1':'Dataset title and DOI consistent; registry credits Zic et al. (2023), publisher CSIRO. Prefer deposited creator/year/version citation; no measurement bodies accessed.',
'D2':'DOI identifies CMS 2025 measurement dataset; manuscript is descriptive rather than exact deposited title. Use preferred title/year/version; no measurement bodies accessed.',
'W01':'Creator order differs: DataCite Beardsley; Blackwell, manuscript Blackwell; Beardsley. Reconcile deposited title page/version, not automatic author-order replacement. Monograph remains single-author.',
'W02':'Title and creator order consistent modulo typography; add verified year if adopted. Source-content support not certified.',
'W03':'Title consistent modulo punctuation; historical source register with no detected bracketed citation is not automatically an error.',
'W04':'DOI duplicate of W19 already disclosed; consolidate publication reference with provenance aliases retained.',
'W05':'Registry includes parenthetical division subtitle omitted in manuscript; check preferred title against deposited title page.',
'W06':'DOI duplicate of W16 already disclosed; registry ends Room-Temperature while W16 adds Superconductivity. Reconcile deposited title page and retain one canonical citation.',
'W07':'Title consistent modulo typography; source-content support not certified.',
'W08':'Title consistent modulo typography; source-content support not certified.',
'W09':'Version/title discrepancy: manuscript v3.0, DataCite ODIM-U v1.2 relative-entropy-action title. Reconcile deposited PDF/version/hash before correction.',
'W10':'Substantive title discrepancy: manuscript Ontological Decoherence title, DataCite ODIM-U v1.2 relative-entropy-action title (2025). Reconcile deposited PDF/version/hash.',
'W11':'Manuscript adds QSTF v1.0 prefix absent from catalog title; check preferred title, not demonstrated wrong DOI.',
'W12':'Title discrepancy: manuscript Observer-Dependent Proper-Time Dilation..., DataCite The Quiet Scalar Time Framework v2.0. Reconcile deposited PDF/version/hash.',
'W13':'Manuscript adds substantial subtitle absent from catalog title; verify preferred full title against deposited PDF.',
'W14':'Academia non-DOI record returned HTTP403; identity and public accessibility unverified in this audit.',
'W15':'Title discrepancy: manuscript Projection-Capacity title, DataCite The Hillbilly Foundry: How Finite Observers Forge the Universe. Reconcile deposited PDF/version/hash.',
'W16':'Same DOI as W06; manuscript adds Superconductivity beyond registry title. Reconcile deposited title page; duplicate already disclosed.',
'W17':'Minor expanded title: manuscript specifies D0 where registry says CMS UPC Data; check preferred title.',
'W18':'Title consistent modulo typography; source-content support not certified.',
'W19':'Same DOI as W04, already disclosed. Retain provenance alias but one canonical publication reference.',
'W20':'Subtitle discrepancy: manuscript Where Geometry...Forged from Capacity and Expansion, registry A Projection-Capacity Framework for Emergent Geometry, Time, and Physical Law. Reconcile deposited version.',
'W21':'Title consistent modulo typography; source-content support not certified.',
'W22':'Title discrepancy: manuscript Quiet Scalar Vehicle Bubble Engine, registry Quiet-Scalar Control on a 4-D ODIM-Foundry Manifold: A Virtual Vehicle-Bubble Simulation. Reconcile deposited PDF/version/hash.',
'W23':'Academia non-DOI record returned HTTP403; accessibility/identity unverified. This record does not license the new supplement.',
'W24':'Title consistent modulo typography; source-content support not certified.',
'W25':'Manuscript omits registry Storm-Chaser subtitle; check preferred deposited title.',
'W26':'High-confidence catalog identity discrepancy: manuscript Physics III / Moving Storm, registry Physics II / Schwarzschild Falloff (same title as W25, distinct DOI). Reconcile deposited PDF/version/hash before correction.',
'W27':'Metadata/PDF title conflict already explicitly disclosed in manuscript; not a newly undisclosed error. Catalog year 2025; confirm deposited version and crosswalk.',
'W28':'Academia non-DOI record returned HTTP403; manuscript already distinguishes uploaded-PDF title from catalog Math 2 5 label. Not independently verified here.',
'W29':'Title consistent modulo typography; source-content support not certified.'}
p=ROOT/'reference_audit.csv'
with p.open(newline='') as f:
 reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
assert set(notes)=={r['label'] for r in rows}
for r in rows:
 r['manual_review']=notes[r['label']]
 if r['label']=='R2':
  r.update(registry_status='Crossref_unresolved_OpenAlex_independently_verified',registry_title='Completely positive maps and entropy inequalities',registry_authors='Göran Lindblad',registry_year='1975',registry_url='https://doi.org/10.1007/BF01609396',metadata_api='https://openalex.org/W2027561650')
 if r['label'] in ['W14','W23','W28']:r['registry_status']='non_DOI_HTTP403_unverified'
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
p=ROOT/'citation_structure_checks.json'; checks=json.loads(p.read_text())
checks.update(crossref_datacite_retrieved_unique_DOIs=31,independently_verified_OpenAlex_DOIs=['10.1007/BF01609396'],unique_DOIs_with_bibliographic_index_evidence=32,unresolved_DOIs=[],failed_initial_registry_attempts=['10.1007/BF01609396'],non_DOI_HTTP403=['W14','W23','W28'],retrieved_field_scope='The historical retrieved=31 field counts Crossref/DataCite responses only; OpenAlex independently resolves the remaining DOI.',citation_scan_limit='Bracketed label/range syntax only; source inventory entries may intentionally lack in-text citations.',all_DOI_landing_pages_or_deposited_fulltexts_checked=False)
p.write_text(json.dumps(checks,indent=2)+'\n')
# Structural scan of the whole Markdown; no inference of full proof correctness.
headings=[]
for no,line in enumerate(s.splitlines(),1):
 if re.match(r'^#{1,6} ',line):headings.append((no,line))
ids=set(); chapters=set(); app=set()
for _,h in headings:
 text=re.sub(r'^#+\s+','',h)
 m=re.match(r'Appendix ([A-O])\.',text)
 if m: app.add(m[1]);ids.add(m[1]);continue
 m=re.match(r'((?:\d+|[A-O])(?:\.\d+)*)(?:\.|\s)',text)
 if m:
  ids.add(m[1])
  if m[1].isdigit():chapters.add(m[1])
refrows=[]
pat=r'(?:(Sections?|§)\s*(\d+(?:\.\d+)*)|(Chapters?)\s+(\d+)|(Appendix)\s+([A-O](?:\.\d+)*))'
for m in re.finditer(pat,s):
 typ=m[1] or m[3] or m[5];target=m[2] or m[4] or m[6]
 refrows.append(dict(line=s.count('\n',0,m.start())+1,reference=m[0],target=target,heading_exists=target in ids))
# Equation numbers are separate plain Markdown paragraphs in this edition.
eqnums=[int(x) for x in re.findall(r'^\((\d+)\)\s*$',s,re.M)]
fields7=['Assumptions','Definitions','Theorem Statement','Proof or Proof Obligation','Success Criteria','Failure Criteria','Current Status']
sections=[]
for i,(line,h) in enumerate(headings):
 if h.startswith('# '):continue
 end=headings[i+1][0]-1 if i+1<len(headings) else len(s.splitlines())
 body='\n'.join(s.splitlines()[line:end])
 missing=[f for f in fields7 if f'**{f}.**' not in body]
 sections.append(dict(line=line,heading=h,missing_scope_fields=missing))
registry=list(csv.DictReader((MASTER/'frontier_register.csv').open()))
byid={r['id']:r for r in registry}
assert all(byid[t]['primary_classification']=='Open Theorem Program' for t in ['T4F','T5','T6','T7'])
# Page metadata only; deliberately do not extract PDF text with pypdf.
pdf=PdfReader(str(MASTER/'full_paper.pdf'))
dests=collections.defaultdict(list)
for k,v in pdf.named_destinations.items(): dests[pdf.get_destination_page_number(v)+1].append(k)
visual={1,2,15,16,17,18,19,20,21,22,23,24,34,35,36,37,38,39,54,55,60,61,64,65,79,80,83,84,93,94,95,136,139,146,168,169,170,171,172,173,174,175,176,177,178,179}
assert len(visual)==46
with (ROOT/'page_review_ledger.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['PDF_page','visual_review','PDF_text_review','named_destinations_starting_here','scope_and_limits','open_action']);w.writeheader()
 for page in range(1,len(pdf.pages)+1):
  w.writerow(dict(PDF_page=page,visual_review='REVIEWED' if page in visual else 'NOT_REVIEWED',PDF_text_review='READ' if page<=6 else 'not_tracked_as_separate_text_pass',named_destinations_starting_here='; '.join(sorted(dests[page])),scope_and_limits='Page image inspected for rendering and local meaning; not independent theorem certification.' if page in visual else 'Whole-source structural checks do not substitute for a visual/proof review of this page.',open_action='Apply report findings and recheck after revision.' if page in visual else 'Visual page-by-page review remains open.'))
abstract=s.split('## Abstract',1)[1].split('**Keywords:**',1)[0]
abstract_body=abstract.split('\n\n\n',1)[-1].strip()
result=dict(manuscript_SHA256=sha,manuscript_unchanged=True,PDF_pages=len(pdf.pages),visual_pages_reviewed=len(visual),visual_pages_remaining=len(pdf.pages)-len(visual),visual_reviewed_pages=sorted(visual),whole_document_proof_certificate=False,heading_count=len(headings),scope_contract_count=s.count('**Current Status.**'),non_part_section_count=len(sections),sections_with_missing_fields=[r for r in sections if r['missing_scope_fields']],numbered_equations=eqnums,numbered_equations_unique=len(set(eqnums))==len(eqnums),numbered_equations_contiguous=eqnums==list(range(1,33)),cross_reference_scope='Explicit single target after Section(s), section sign, Chapter(s), Appendix; ranges only check initial target. Does not certify all prose/table/figure references or rendered page links.',explicit_reference_occurrences=refrows,unresolved_explicit_heading_targets=[r for r in refrows if not r['heading_exists']],frontier_rows=len(registry),frontier_classifications=dict(collections.Counter(r['primary_classification'] for r in registry)),parent_T4F_T5_T6_T7_remain_open=True,T8_status='FORMALIZABLE / NOT REGISTERED; no empirical test performed',documentary_scope_sentence_occurrences=s.count('This section records scope or attribution; it asserts no independent scientific theorem.'),abstract_prose_approximate_whitespace_words=len(abstract_body.split()),abstract_word_count_method='Prose after scope-contract block, whitespace-separated; journal-specific counting not applied.',limitations=['No automatic status-keyword scan proves semantic consistency of every theorem.','Full rendered-page review remains incomplete.','No clean dependency installation or independent replication.'])
(ROOT/'structural_audit_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['explicit_reference_occurrences','visual_reviewed_pages','numbered_equations']},indent=2))
print('Archive SHA256',hashlib.sha256((ROOT/'verification_supplement_v4.6.zip').read_bytes()).hexdigest())
