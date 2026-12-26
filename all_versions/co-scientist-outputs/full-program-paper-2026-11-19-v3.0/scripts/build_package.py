"""Package v3.0 while retaining the scientific payload and the v2.3 snapshot."""
from pathlib import Path
import zipfile,json,hashlib,tempfile,subprocess
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.3/full_program_paper_and_code_v2.3.zip')
ROOT='hillbilly_frontier_full_program/'
def sha(b):return hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(BASE) as old:
 assert old.testzip() is None
 mapping={n[len(ROOT):]:('old',n) for n in old.namelist() if not n.endswith('/')}
 historical=['paper/full_paper.'+e for e in ['md','docx','pdf','tex']]+['README.md','LATEX_README.md','revision_summary.md','revision_checks.json','document_checks.json','pdf_render_checks.json','MANIFEST.json','SHA256SUMS','revision_v2.3.patch']
 historical += [k for k in mapping if k.startswith('document_build_logs/')]
 for key in historical:
  if key in mapping:mapping['history/v2.3/'+key]=mapping[key]
 for ext in ['md','docx','pdf','tex']:mapping['paper/full_paper.'+ext]=('file',P/('full_paper.'+ext))
 for name in ['README.md','LATEX_README.md','revision_summary.md','revision_checks.json','revision_v3.0.patch','document_checks.json','pdf_render_checks.json','monograph_checks.json']:mapping[name]=('file',P/name)
 for folder in ['scripts','sections']:
  for p in (P/folder).rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts:mapping[str(p)]=('file',p)
 for name in ['pandoc_build.log','word_validation.log','pdf_build.log','latex_export.log','latex_parse.log']:
  if (P/name).exists():mapping['document_build_logs/'+name]=('file',P/name)
 prefixes=('co-scientist-outputs/','apps/','.academia-profile/')
 scientific=[n[len(ROOT):] for n in old.namelist() if not n.endswith('/') and n[len(ROOT):].startswith(prefixes)]
 assert all(mapping[n]==('old',ROOT+n) for n in scientific)
 checks=json.loads((P/'revision_checks.json').read_text());checks['inherited_scientific_payload_files_byte_preserved']=len(scientific)
 (P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
 def data(value):return old.read(value[1]) if value[0]=='old' else value[1].read_bytes()
 for name in ['MANIFEST.json','SHA256SUMS']:mapping.pop(name,None)
 entries=[{'path':arc,'bytes':len(b),'sha256':sha(b)} for arc,value in sorted(mapping.items()) for b in [data(value)]]
 manifest={'format_version':1,'revision':'3.0','scope':'All distributed payload files excluding this manifest and SHA256SUMS to avoid self-reference.','base_archive_sha256':sha(BASE.read_bytes()),'files':entries}
 (P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
 (P/'SHA256SUMS').write_text(''.join(e['sha256']+'  '+e['path']+'\n' for e in entries)+sha((P/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n')
 mapping['MANIFEST.json']=('file',P/'MANIFEST.json');mapping['SHA256SUMS']=('file',P/'SHA256SUMS')
 target=P/'full_program_paper_and_code_v3.0.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for arc,value in sorted(mapping.items()):
   assert not arc.startswith('/') and '..' not in Path(arc).parts and not arc.startswith('uploads/')
   z.writestr(ROOT+arc,data(value))
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
 for e in entries:assert sha(z.read(ROOT+e['path']))==e['sha256']
 # Verify exact preservation by bytes, not just the inherited mapping tags.
 with zipfile.ZipFile(BASE) as old:
  for arc in scientific:assert old.read(ROOT+arc)==z.read(ROOT+arc)
 with tempfile.TemporaryDirectory(prefix='frontier-v30-extract-') as temp:
  z.extractall(temp);root=Path(temp)/ROOT
  verified=subprocess.run(['python3','verify_integrity.py'],cwd=root,capture_output=True,text=True,check=True)
  consistency=subprocess.run(['python3','co-scientist-outputs/full-program-paper-2026-11-19-v3.0/scripts/verify_monograph.py'],cwd=root,capture_output=True,text=True,check=True)
report={'revision':'3.0','created_at':datetime.now(timezone.utc).isoformat(),'archive_bytes':target.stat().st_size,'archive_sha256':sha(target.read_bytes()),'payload_files':len(entries),'CRC_pass':True,'all_payload_hashes_match':True,'extracted_integrity_check':json.loads(verified.stdout),'extracted_monograph_checks_passed':json.loads(consistency.stdout)['checks_passed'],'inherited_scientific_payload_files_byte_preserved':len(scientific),'reserved_measurement_bodies_included':False,'LaTeX_included':True,'LaTeX_compiled':False}
(P/'archive_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
