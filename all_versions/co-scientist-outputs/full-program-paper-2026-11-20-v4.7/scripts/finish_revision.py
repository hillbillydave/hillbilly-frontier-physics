"""Produce bounded revision evidence, provenance crosswalk and current-page ledger."""
from pathlib import Path
import re,csv,json,hashlib,sys,zipfile
P=Path(__file__).resolve().parent.parent;B=P.parent/'full-program-paper-2026-11-20-v4.6';S=P.parent/'v4.7-supporting-materials'
s=(P/'full_paper.md').read_text();old=(B/'full_paper.md').read_text();hashfile=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
abstract=old[old.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):old.index('**Keywords:**')];assert abstract in s
assert s.splitlines()[0]==old.splitlines()[0]
suites=[('verify_theorems.py','theorem_checks.json',32),('verify_source_maps.py','source_map_checks.json',24),('verify_reconciliation.py','reconciliation_checks.json',61),('verify_restoration.py','restoration_checks.json',22),('verify_reference_coupling.py','reference_coupling_checks.json',38),('verify_precision_closures.py','precision_closure_checks.json',41)]
for script,report,n in suites:
 assert (P/'scripts'/script).read_text()==(B/'scripts'/script).read_text().replace('v4.6','v4.7').replace("'4.6'","'4.7'")
 r=json.loads((P/report).read_text());assert r['checks_passed']==n and all(x.get('passed',x.get('pass',False)) for x in r['checks'])
oldrows={r['label']:r for r in csv.DictReader((P.parent/'v4.6-publication-readiness-audit/reference_audit.csv').open())}
dep=json.loads((P/'deposited_identity_checks.json').read_text())
notes={
'W01':'Deposited title page confirms Blackwell then Beardsley; catalog order differs. Sole authorship of this monograph is unchanged.',
'W04':'Inventory alias of W19, not an independent publication.',
'W06':'Inventory alias of W16; deposited title includes Superconductivity.',
'W09':'Local v3.0 PDF and deposited file are byte-identical. Version DOI 18766134; concept DOI 17930969. Former W09 DOI 18240974 contains v1.2, not v3.0. Catalog title/year conflict is explicit.',
'W10':'Local v3.5 title page and date verified. No matching public version DOI verified. Former concept DOI 17930969 resolves to W09 v3.0. Public Academia access not certified.',
'W12':'Deposited title/version verified; shorter catalog title retained as a disclosed alternate.',
'W14':'Local profile title page verified; public HTTP403 was not resolved.',
'W15':'Deposited title/date verified; catalog alternate explicitly noted.',
'W16':'Deposited full title/date verified; canonical record for W06.',
'W19':'Canonical publication entry for inventory alias W04.',
'W20':'Deposited title/subtitle/date verified; catalog subtitle conflict disclosed.',
'W22':'Deposited title/date verified. Vehicle Bubble Engine is an inventory alias, not the deposited title.',
'W23':'Local title page/date verified; public HTTP403 unresolved. Historical license does not automatically license the new supplements.',
'W26':'Deposited Physics III title/date verified. Catalog incorrectly repeats Physics II. This is not a wrong deposited Physics III PDF.',
'W27':'Inventory alias of W09 version DOI 18766134; catalog v1.2 title differs from deposited v3.0 PDF. Not an independent work.',
'W28':'Uploaded v1.2 title/date verified; same-title public PDF 18240974 verified, but files are not byte-identical. Academia public access unresolved.',
'R7':'Crossref/OpenAlex metadata and full arXiv HTML checked; sections II-III support natural-log quantum Pinsker constant, VI develops sharp lower bounds. CiteRight author-name error corrected against primary metadata.',
'R8':'Crossref/OpenAlex metadata and APS abstract checked; used for maximum-entropy inference, not physical selection of reference policy.',
'R9':'Crossref bibliographic metadata checked; cited for contraction principle. No new full-text priority review claimed.'}
# Deposit download labels W09/W10 were original audit labels, not final canonical identities.
depmap={'W01':'W01','W09':'W10','W12':'W12','W15':'W15','W16':'W16','W20':'W20','W22':'W22','W26':'W26','W27':'W10','W28':'W09'}
entries=re.findall(r'^\*\*\[([^]]+)\]\*\* (.*)$',s,re.M);assert len(entries)==40
cols=['label','previous_DOI','current_DOIs','identity_review','evidence_scope','deposited_file_SHA256','downloaded_checksum_matches','public_access_limit','current_entry']
with (P/'reference_provenance_v4.7.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
 for label,entry in entries:
  o=oldrows.get(label,{});d=dep.get(depmap.get(label,''),{})
  scope='Deposited PDF title page and hash checked this revision' if d else ('Local PDF title page checked this revision' if label in ['W10','W14','W23'] else 'Prior metadata audit carried forward; no new full-text identity/priority certification')
  if label in ['R7','R8','R9']:scope='New external reference evidence; see identity_review'
  w.writerow(dict(label=label,previous_DOI=o.get('doi',''),current_DOIs='; '.join(re.findall(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+',entry)),identity_review=notes.get(label,o.get('manual_review','')),evidence_scope=scope,deposited_file_SHA256=d.get('sha256',''),downloaded_checksum_matches=d.get('deposited_checksum_matches',''),public_access_limit='Public Academia access unresolved or not certified' if label in ['W10','W14','W23','W28'] else 'Identity evidence is not full supporting-passage or priority verification',current_entry=entry))
reviewed={1,14,20,43,51,57,58,61,90,91,127,130,136,159,160,165,166,167,168,169}
notespage={1:'Title, sole authorship, preserved abstract; formal abstract scope contract retained.',14:'T1 and explicit parent scope inheritance readable.',20:'Quantum Pinsker citation and natural-log bound readable.',43:'Physical energy/source identification remains an assumption, not a derivation.',51:'Local reference sensitivity notation improved; some plain source notation remains elsewhere.',57:'Kernel fixture notation corrected; Green function displayed on three aligned lines.',58:'Overdamped comparison and initial-layer limitations retained.',61:'Metric ansatz remains conjectural and conservation-aware.',90:'Confirmed self-funding; competing interests explicitly pending.',91:'Accurate limits on support packages and public availability.',127:'Table 2 fits without obvious clipping; finite development-workflow record only.',130:'Table 1 fits; remaining raw inline superscript notation is not globally repaired.',136:'Reservation table begins and continues on following page; eligibility remains unresolved.',159:'Contraction notation corrected; maximum-entropy prose still contains some literal notation.',160:'Contraction error powers and coupled theorem readable.',165:'References inherit named parent contract; open-program limits preserved.',166:'New references and dataset citations readable; seven fields retained.',167:'Version DOI and inventory aliases checked after final amendment.',168:'Deposited-title conflicts and Physics III identity readable.',169:'W27 alias and W28 date checked after final amendment.'}
with (P/'page_review_ledger_v4.7.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['edition','PDF_page','visual_status','scope_or_remaining_work'])
 for page in range(1,170):w.writerow(['4.7',page,'targeted_image_review' if page in reviewed else 'not_visually_reviewed_this_edition',notespage.get(page,'Open: no whole-page image/proof sign-off in this revision.')])
local=Path('.academia-profile/pdfs/academia-164793185.pdf');assert hashfile(local)==dep['W10']['sha256']
labels={x[0] for x in entries};cites=[]
for group in re.findall(r'\[((?:R\d+|D\d+|W\d+)(?:\s*,\s*(?:R\d+|D\d+|W\d+))*)\]',s):cites.extend(re.findall(r'[RDW]\d+',group))
assert set(cites)<=labels
q=dict(revision='4.7',frozen_v46_MD_SHA256=hashfile(B/'full_paper.md'),final_MD_SHA256=hashfile(P/'full_paper.md'),final_PDF_SHA256=hashfile(P/'full_paper.pdf'),abstract_prose_unchanged=True,title_unchanged=True,sole_author='David E. Blackwell',all_six_verification_suites_pass=True,total_finite_checks=218,verifier_sources_identical_except_edition_strings=True,bibliographic_labels=40,unknown_labels_in_scanned_bracket_syntax=[],deposited_PDFs_checked=9,deposited_checksums_all_match=all(x['deposited_checksum_matches'] for x in dep.values()),W09_local_v30_SHA256=hashfile(local),W09_version_DOI='10.5281/zenodo.18766134',W09_concept_DOI='10.5281/zenodo.17930969',targeted_visual_pages=sorted(reviewed),targeted_visual_page_count=len(reviewed),unreviewed_pages=169-len(reviewed),full_visual_or_proof_certification=False,competing_interests_confirmed=False,license_selected=False,publicly_deposited=False,held_out_measurements_or_outcomes_accessed=False,protocol_registered=False,new_empirical_thresholds_selected=False)
(P/'final_revision_QA.json').write_text(json.dumps(q,indent=2)+'\n')
print(json.dumps(q,indent=2))
