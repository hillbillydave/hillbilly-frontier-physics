"""Validate correction invariants and stage a bounded, explicitly unpublished deposit candidate."""
from pathlib import Path
import json,hashlib,re,csv,zipfile,shutil,subprocess,sys
P=Path(__file__).resolve().parent.parent;B=P.parent/'full-program-paper-2026-11-20-v4.8';S=P.parent/'v4.8.1-supporting-materials';A=P/'audit';D=S/'deposit_candidate';D.mkdir(exist_ok=True);h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert h(B/'full_paper.md')=='a4efb32980105429dd4e697dff673f23b3e5467b42b83d375023d2438427f62f'
assert h(B/'full_paper.pdf')=='ebe769aa181f4f003c122e3efd5503096ce0e9866719ead7e239606cd780e24a'
a=(P/'full_paper.md').read_text();b=(B/'full_paper.md').read_text()
assert 'this version 4.7 monograph' not in a
assert a[a.index('## 22. T8B'):a.index('## 23. T8C')]==b[b.index('## 22. T8B'):b.index('## 23. T8C')]
assert a[a.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):a.index('**Keywords:**')]==b[b.index('The Hillbilly Frontier Physics Framework is developed as one theorem program'):b.index('**Keywords:**')]
for f in ['frontier_register.csv','pulsar_preregistration_template.md','LICENSE_IBPUL-X.1_original.pdf']:assert (P/f).read_bytes()==(B/f).read_bytes()
def getmath(file):
 ast=json.loads(subprocess.run(['pandoc',str(file),'--from=markdown+tex_math_dollars-fancy_lists','--to=json'],capture_output=True,text=True,check=True).stdout);out=[]
 def visit(obj):
  if isinstance(obj,dict):
   if obj.get('t')=='Math':out.append(obj['c'])
   for v in obj.values():visit(v)
  elif isinstance(obj,list):
   for v in obj:visit(v)
 visit(ast);return out
assert getmath(P/'full_paper.md')==getmath(B/'full_paper.md')
assert re.findall(r'^\((\d+)\)\s*$',a,re.M)==re.findall(r'^\((\d+)\)\s*$',b,re.M)
sys.path.insert(0,str(P/'scripts'));from formal_sections import audit
contracts=audit(a);assert contracts['all_sections_have_seven_fields'];(P/'section_contract_checks.json').write_text(json.dumps(contracts,indent=2)+'\n')
suites=[('verify_theorems.py','theorem_checks.json',32),('verify_source_maps.py','source_map_checks.json',24),('verify_reconciliation.py','reconciliation_checks.json',61),('verify_restoration.py','restoration_checks.json',22),('verify_reference_coupling.py','reference_coupling_checks.json',38),('verify_precision_closures.py','precision_closure_checks.json',41)]
for script,report,n in suites:
 expected=(B/'scripts'/script).read_text().replace('v4.8','v4.8.1').replace("'4.8'","'4.8.1'")
 assert (P/'scripts'/script).read_text()==expected
 checks=json.loads((P/report).read_text());assert checks['checks_passed']==n and all(x.get('passed',x.get('pass',False)) for x in checks['checks'])
assert json.loads((P/'theorem_checks.json').read_text())['manuscript_sha256']==h(P/'full_paper.md')
layout=json.loads((P/'math_layout_checks.json').read_text());assert layout['numbered_formula_label_pairs_checked']==32 and layout['numbered_formula_labels_kept_together']
assert len(layout['math_placements'])==1132
assert all(x['x_px']>=66.7 and x['x_px']+x['width_px']<=749.3 for x in layout['math_placements'])
with (A/'math_placement_inventory.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(layout['math_placements'][0]));w.writeheader();w.writerows(layout['math_placements'])
with (A/'page_audit_ledger.csv').open() as f:rows=list(csv.DictReader(f))
coverage={v:sum(x['edition']==v and x['visual_review']=='reviewed' for x in rows) for v in ['4.8','4.8.1']};assert coverage=={'4.8':28,'4.8.1':16}
for x in json.loads((S/'fresh_extraction_tests.json').read_text()):assert x['returncode']==0 and x['archive_SHA256']==h(S/x['archive'])
doc=json.loads((P/'document_checks.json').read_text());assert doc['Word_schema_validation_pass'] is True and doc['native_Word_math_objects']==1132 and doc['PDF_pages']==193
qa=dict(revision='4.8.1',base_v48_MD_unchanged=True,base_v48_PDF_unchanged=True,manuscript_SHA256=h(P/'full_paper.md'),PDF_SHA256=h(P/'full_paper.pdf'),abstract_unchanged=True,all_1132_recognized_math_expressions_identical_to_v48=True,all_373_display_formulas_unchanged=True,all_32_numbered_labels_unchanged=True,chapter22_unchanged=True,frontier_and_preregistration_files_byte_identical=True,section_contracts=contracts['sections_checked'],all_218_finite_checks_pass=True,verifiers_identical_except_edition_strings=True,original_license_byte_identical=True,all_page_mechanical_screen_both_editions=True,visual_pages_reviewed=coverage,final_visual_pages_pending=177,full_manual_visual_audit_complete=False,all_proofs_checked=False,all_32_PDF_formula_label_pairs_same_page=True,all_1132_math_images_within_horizontal_body_bounds=True,cohort_measurement_bodies_retrieved_or_reopened=False,investigator_flags_modified=False,investigator_declarations_signed=False,confirmatory_test_executed=False,public_upload=False,public_DOI_issued=False,license_amended_or_newly_signed=False)
(P/'final_revision_QA.json').write_text(json.dumps(qa,indent=2)+'\n')
# Everything intended as a current release is staged with role/version/hash metadata.
roles={'full_paper.pdf':'Current reading monograph: 170 manuscript +23 original-license pages','full_paper.docx':'Matching editable manuscript; original license remains separate','full_paper.md':'Matching source master','full_paper.tex':'Matching standalone TeX export, parsed but not compiled','LICENSE_IBPUL-X.1_original.pdf':'Complete unchanged original custom license','RIGHTS_NOTICE.md':'Rights-limited application; prior/third-party exclusions','license_review.md':'Preserved v4.8 legal-risk review, not a legal opinion or amendment','revision_summary.md':'Current correction and audit-scope summary','technical_audit.md':'Current first-stage notation/rendering audit with explicit remaining coverage','frontier_register.csv':'Unchanged 104-row research frontier register','pulsar_preregistration_template.md':'Unchanged draft protocol, not a registration'}
for f in roles:shutil.copy2(P/f,D/f)
for f in ['verification_supplement_v4.8.1.zip','source_format_build_kit_v4.8.1.zip']:
 shutil.copy2(S/f,D/f);roles[f]='Current limited six-suite verification supplement' if f.startswith('verification') else 'Current independent format-build kit'
(D/'THIRD_PARTY_NOTICES.md').write_text('''# Third-party and prior-rights notices — incomplete clearance record

This is a rights-boundary notice, not a completed file-level legal audit. Read RIGHTS_NOTICE.md and license_review.md. X.1 is a custom use-restricted instrument, not OSI-approved open source. Prior licenses remain effective as applicable; do not add X.1 restrictions to third-party code or data and assume compatibility.

- Institutional PPTA-DR3 inputs [D1] retain CSIRO attribution and the reported CC BY-SA 4.0 terms. Reserved measurement bodies are not included. Metadata/hash reservation is not validation or blinding certification.
- CMS/HEPData [D2] and every other cited dataset retain their source-specific terms. No blanket ownership/relicense is claimed.
- Source-specific Beardsley coauthor credits and third-party mathematical references remain in the manuscript. This monograph’s sole-author attribution does not transfer another author’s rights.
- NumPy, SciPy, pypdf, lxml, WeasyPrint, Pandoc, Node.js, docx and MathJax are separately provisioned dependencies, not vendored here. Their licenses and notices remain applicable. Consult the installed/distributed versions’ license files; dependency declarations are not compatibility clearance.
- PDF/Word font use includes DejaVu font families; subsets are embedded in generated documents. Font rights are separate from the manuscript license. No new blanket font relicense is asserted.
- Earlier material may already carry continuing Creative Commons or other grants. The current author-controlled-contribution notice cannot revoke existing permissions or bind independent creation through copyright alone.

Before public deposit, complete the ownership/compatibility inventory and any required attribution notices, settle custom-license repository metadata, and obtain author approval. No legal enforceability certificate or clearance of every cited/reproduced item is supplied.
''')
legacy=P.parent/'full-program-paper-2026-11-19-v3.0/full_program_paper_and_code_v3.0.zip'
metadata=dict(format='Descriptive staging metadata only; not a Zenodo API payload',title=a.splitlines()[0][2:],version='4.8.1',resource_type='Research-program monograph / working paper',creators=[dict(name='Blackwell, David E.',orcid='0009-0001-8447-9113',role='Sole author and framework developer')],date='2026-11-20',date_basis='UTC',description='Conditional mathematical program and finite verification, not a completed physical theory, registered protocol or held-out empirical validation.',funding='Self-funded by the author; no external funding or financial support received.',license=dict(selected_instrument='IBPUL-X.1',original_date='2026-04-22',file='LICENSE_IBPUL-X.1_original.pdf',custom_use_restricted=True,OSI_open_source_claim=False,repository_license_identifier=None,identifier_mapping_pending=True,third_party_clearance_complete=False),historical_archive=dict(workspace_path=str(legacy),version='3.0',role='Historical full available research-code archive; not the current manuscript/supplement',included_in_candidate=False,file_size_bytes=legacy.stat().st_size,archive_contents_or_checks_not_rerun_here=True,public_DOI=None),public_upload_performed=False,public_DOI=None,remaining_gates=['Author-approved public release','Custom license metadata and legal/third-party review','Remaining mathematical/visual/priority review','Repository metadata and actual deposit/retrieval testing'],empirical_status=dict(cohort_reserved_not_certified_untouched=True,investigator_declarations_pending=True,public_registration=False,confirmatory_results=False))
(D/'deposit_metadata_draft.json').write_text(json.dumps(metadata,indent=2)+'\n')
(D/'README.md').write_text('''# v4.8.1 deposit candidate — not publicly deposited

**David E. Blackwell, sole Author and Framework Developer.** This is the matching current-edition artifact set staged for author review, not upload authorization, a public Zenodo record, a DOI or a completed legal clearance.

## Current artifacts

- full_paper.pdf: primary 193-page reading edition, including the original 23-page license at the end.
- full_paper.md, full_paper.docx and full_paper.tex: matching master/editable exports. TeX is not compiled. Keep these files with the separate original license.
- verification_supplement_v4.8.1.zip: the six current finite suites, expected reports and integrity-checking runner; 218 checks, not the full historical program.
- source_format_build_kit_v4.8.1.zip: current source/builders/dependency declarations; builds without a sibling-edition manuscript. PDF formula/label association is checked during layout.
- LICENSE_IBPUL-X.1_original.pdf, RIGHTS_NOTICE.md, THIRD_PARTY_NOTICES.md and license_review.md: original instrument, rights boundaries and unresolved legal/compatibility issues. No X.2 amendment was adopted.
- revision_summary.md and technical_audit.md: changes, findings and explicit coverage limits.
- frontier_register.csv and pulsar_preregistration_template.md: preserved research register and **unregistered, uncompleted** empirical template.
- deposit_inventory.json: roles, bytes and SHA-256 identities. deposit_metadata_draft.json is descriptive staging metadata, not a complete API payload.

## Historical material is separate

The earlier workspace file co-scientist-outputs/full-program-paper-2026-11-19-v3.0/full_program_paper_and_code_v3.0.zip is the frozen **historical v3.0 full available research-code archive**. It is deliberately not included here. Its old manuscript and execution map must not be represented as containing v4.8.1. No public DOI for that archive is asserted. A separately verified repository relationship can be added only after a real record is identified.

## Checks and remaining gates

Both nested support ZIPs passed fresh-extraction execution using installed dependencies; this is not clean installation or independent empirical replication. Verify SHA-256 before use. The candidate itself was extraction/hash tested but not retrieved from a public repository.

Before upload: finish author/legal/license-metadata decisions and third-party notices; verify repository metadata, date convention and requested version relationship; authorize the release; then perform actual upload and public retrieval/run testing. Full manual page/proof review is still open. The title date is 20 November 2026 UTC; no local timezone was assumed.

This is not a held-out validation, preregistered result, signed exposure declaration or authorization to execute the confirmatory protocol. Reserved measurement bodies are absent. A software checksum is not scientific validation or evidence of investigator ignorance.
''')
roles.update({'THIRD_PARTY_NOTICES.md':'Explicit third-party/prior-rights boundaries; clearance remains incomplete','deposit_metadata_draft.json':'Descriptive metadata draft and historical/current relationship','README.md':'Artifact roles, historical boundary and open release gates'})
inventory={'version':'4.8.1','not_publicly_deposited':True,'files':[dict(path=f,role=role,bytes=(D/f).stat().st_size,sha256=h(D/f)) for f,role in roles.items()]}
(D/'deposit_inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
(D/'SHA256SUMS.json').write_text(json.dumps({x.name:h(x) for x in sorted(D.iterdir()) if x.is_file() and x.name!='SHA256SUMS.json'},indent=2)+'\n')
with zipfile.ZipFile(S/'deposit_candidate_v4.8.1.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(D.iterdir()):
  if f.is_file():z.write(f,Path('v4.8.1-deposit-candidate')/f.name)
assert zipfile.ZipFile(S/'deposit_candidate_v4.8.1.zip').testzip() is None
import tempfile
with tempfile.TemporaryDirectory(prefix='v481-deposit-integrity-') as temporary:
 with zipfile.ZipFile(S/'deposit_candidate_v4.8.1.zip') as z:z.extractall(temporary)
 extracted=Path(temporary)/'v4.8.1-deposit-candidate'
 for name,expected in json.loads((extracted/'SHA256SUMS.json').read_text()).items():assert h(extracted/name)==expected,name
 for item in json.loads((extracted/'deposit_inventory.json').read_text())['files']:
  assert h(extracted/item['path'])==item['sha256'] and (extracted/item['path']).stat().st_size==item['bytes']
(S/'deposit_extraction_checks.json').write_text(json.dumps({'archive':'deposit_candidate_v4.8.1.zip','archive_SHA256':h(S/'deposit_candidate_v4.8.1.zip'),'fresh_extraction_SHA256_and_inventory_checks_pass':True,'public_retrieval_test':False,'nested_execution_tests_record':'fresh_extraction_tests.json'},indent=2)+'\n')
# Audit evidence is bounded, not a new full research-program archive.
with zipfile.ZipFile(S/'audit_evidence_v4.8.1.zip','w',zipfile.ZIP_DEFLATED) as z:
 manifest={}
 for f in sorted(A.iterdir()):
  if f.is_file():name='audit/'+f.name;z.write(f,name);manifest[name]=h(f)
 for name in ['final_revision_QA.json','section_contract_checks.json','document_checks.json','math_layout_checks.json','license_attachment_checks.json','suite_execution_checks.json','word_validation.log','revision_v4.8.1.patch']+[x[1] for x in suites]:
  z.write(P/name,name);manifest[name]=h(P/name)
 for name in ['fresh_extraction_tests.json','package_manifest.json','deposit_extraction_checks.json']:
  z.write(S/name,name);manifest[name]=h(S/name)
 z.writestr('SHA256SUMS.json',json.dumps(manifest,indent=2)+'\n')
print(json.dumps(qa,indent=2));print('Deposit candidate and bounded audit evidence staged; no upload performed.')
