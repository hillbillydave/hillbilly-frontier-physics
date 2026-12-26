"""Record manuscript provenance and perform non-outcome document checks."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,subprocess,zipfile,xml.etree.ElementTree as ET
P=Path('co-scientist-outputs/research-program-paper-2026-11-17');root=Path('co-scientist-outputs')
paths=[
'unified-research-audit/unified_manuscript.md','unified-research-audit/corpus_inventory.md','unified-research-audit/audit_and_change_ledger.md',
'unified-research-audit/cross_paper_results.json','unified-research-audit/v1.1/bridge_verification.json',
'qstf-workflow-v2/closure_report.md','qstf-workflow-v2/validation_results.json','qstf-workflow-v2/software_freeze.json','qstf-workflow-v2/next_test_gate.md',
'qstf-workflow-v2/software/qstf_core.py','qstf-workflow-v2/software/legacy_reproduction.json',
'qstf-confirmatory-cohort-v1/cohort_selection.md','qstf-confirmatory-cohort-v1/cohort_manifest.json','qstf-confirmatory-cohort-v1/outcome_access_history.json',
'qstf-confirmatory-cohort-v1/selection_before_transfer.json','qstf-confirmatory-cohort-v1/local_source_audit.json','qstf-confirmatory-cohort-v1/author_access_declaration.md']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
sources=[{'path':str(root/n),'sha256':sha(root/n),'bytes':(root/n).stat().st_size} for n in paths]
m=json.loads((root/'qstf-confirmatory-cohort-v1/cohort_manifest.json').read_text());v=json.loads((root/'qstf-workflow-v2/validation_results.json').read_text())
text=(P/'research_program_paper.md').read_text()
assert all(s in text for s in m['selected_sources'])
assert all(not m[k] for k in ['cohort_is_certified_untouched','author_signoff_received','confirmatory_analysis_permitted'])
assert text.count('$$')%2==0
assert len(re.findall(r'^\*\*\[W\d\d\]',text,re.M))==29
assert all('**['+r+']**' in text for r in ['R1','R2','R3','R4','D1','D2'])
with zipfile.ZipFile(P/'research_program_paper.docx') as z:
 assert z.testzip() is None
 xml=ET.fromstring(z.read('word/document.xml'))
 math_count=len(xml.findall('.//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath'))
assert math_count>=30
run=subprocess.run(['python3',str(root/'qstf-confirmatory-cohort-v1/scripts/verify_record.py')],capture_output=True,text=True,check=True)
cohort_checks=json.loads(run.stdout)
# This is PDF structure metadata only, not text extraction or visual inspection.
import importlib.util
if importlib.util.find_spec('pypdf') is None:raise RuntimeError('pypdf is unavailable for PDF structure checks')
from pypdf import PdfReader
reader=PdfReader(P/'research_program_paper.pdf');pages=len(reader.pages)
assert not reader.is_encrypted and pages>10
freeze=json.loads((root/'qstf-workflow-v2/software_freeze.json').read_text())
for name,h in freeze['source_files_sha256'].items():assert sha(root/'qstf-workflow-v2/software'/name)==h
assert not subprocess.check_output(['git','-C',str(root/'qstf-workflow-v2/software'),'status','--porcelain','--untracked-files=all'],text=True).strip()
record={'document_type':'Full working methods/reconstruction paper; not a confirmatory results report',
 'created_at':datetime.now(timezone.utc).isoformat(),'source_records':sources,
 'outputs':[{'path':str(P/n),'sha256':sha(P/n),'bytes':(P/n).stat().st_size} for n in ['research_program_paper.md','research_program_paper.docx','research_program_paper.pdf']],
 'document_checks':{'words_including_references':len(text.split()),'authored_source_references':29,'additional_foundational_references':4,'primary_dataset_identifiers':2,
 'native_word_math_objects':math_count,'pdf_pages':pages,'word_schema_validation':'Passed office/validate.py after removing matrix-layout markup rejected by the validator; mathematical components preserved',
 'pdf_checks':'Opens as an unencrypted PDF with a nonempty page tree; no image-based layout certification claimed',
 'reserved_cohort_offline_record_checks':len(cohort_checks['checks']),'reserved_cohort_offline_record_checks_pass':all(cohort_checks['checks'].values()),
 'original_frozen_software_files_unchanged':True,'original_frozen_software_git_clean':True},
 'scientific_status':{'new_confirmatory_scores_computed':False,'investigator_declaration_received':False,'cohort_certified_untouched':False,'original_joint_action_variation_completed':False,
 'earlier_checks':'The 44/40/56/20 mathematical and numerical records are carried forward from their named sources, not represented as all rerun during manuscript drafting.',
 'software_workflow':'76-test verification and 728-ratio reproduction are carried forward from the frozen release; no new raw candidate measurements were opened to write the paper.'},
 'reserved_cohort_inputs':m['inputs'],
 'access_during_manuscript_preparation':'Reserved-cohort metadata/manifests and the unsigned declaration were read. No candidate measurement-file URLs were requested, bodies inspected, fitted parameters interpreted or forecasts computed.',
 'external_reference_verification':{'citeright_report_id':1889643,'R1':{'doi':'10.1109/18.669301','openalex_id':'W2171801319','year':1998},
 'R2':{'doi':'10.1007/BF01609396','openalex_id':'W2027561650','year':1975,'publisher_abstract_checked':'https://link.springer.com/article/10.1007/BF01609396'},
 'R3':{'doi':'10.1007/978-3-642-24525-1','openalex_id':'W2489724854','year':2012},
 'R4':{'doi':'10.1002/jcpy.1208','openalex_id':'W3110946289','year_note':'2020 online-publication year; journal issue formatting remains for submission-style review'},
 'scope':'Foundational background only. No source-specific PPTA outcome literature was searched. The 29 authored-source citations are inherited from the version-resolved inventory, not a completed priority/bibliography audit.'}}
(P/'paper_sources.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record['document_checks'],indent=2))
