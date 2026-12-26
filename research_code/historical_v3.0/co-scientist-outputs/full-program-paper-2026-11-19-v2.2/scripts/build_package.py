"""Preserve the full v2.1 payload and add the v2.2 framework clarification."""
from pathlib import Path
import zipfile,json,hashlib,tempfile,subprocess
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.1/full_program_paper_and_code_v2.1.zip')
ROOT='hillbilly_frontier_full_program/'
def sha(b):return hashlib.sha256(b).hexdigest()
SUMMARY='''# Version 2.2 — overarching-framework clarification

**Framework Developer: David E. Blackwell.**  
**Date: 19 November 2026**

The manuscript now opens its introduction with the author-supplied description of **The Hillbilly Frontier Physics Framework** as the overarching research program. It includes all nine component categories: ODIM, Quiet Scalar Time Framework, Hillbilly TOE Foundry, observable-reduction/information-geometry benchmarks, modular-energy closure, source-selection/response laws, Holagraph architectures, warp/resonance research, and related development projects.

The title, abstract, authorship statements and conclusion use the overarching name consistently. The manuscript is explicitly one component of the broader program, not a declaration that a final unified physical theory has been achieved. The existing single-author development narrative, tool disclosure and specific source credits remain in place.

All 187 display equations and the complete bibliography are unchanged from v2.1. The full inherited research code, numerical records, data exclusions and scientific limitations are preserved. The original 18 November test report is carried forward with its original date; no new scientific test run is claimed for this prose revision.

The complete package contains PDF, editable Word, Markdown and standalone LaTeX manuscripts, code/notebooks, historical source records, reproduction instructions and integrity hashes. LaTeX passed structural parsing but has not been compiler-tested here; the PDF was produced through Word/LibreOffice. Prior releases remain unchanged, with earlier manuscript snapshots also preserved inside this package.
'''
with zipfile.ZipFile(BASE) as old:
 assert old.testzip() is None
 mapping={n[len(ROOT):]:('old',n) for n in old.namelist() if not n.endswith('/')}
 for key in ['paper/full_paper.md','paper/full_paper.docx','paper/full_paper.pdf','paper/full_paper.tex','README.md','LATEX_README.md','revision_summary.md','revision_checks.json','document_checks.json','MANIFEST.json','SHA256SUMS']:
  mapping['history/v2.1/'+key]=mapping[key]
 readme=old.read(ROOT+'README.md').decode().replace('v2.1','v2.2').replace('Version 2.1','Version 2.2')
 readme=readme.replace('# Hillbilly Frontier Physics — full paper and available research code','# The Hillbilly Frontier Physics Framework — full paper and available research code',1)
 readme=readme.replace('## Start here','''The Hillbilly Frontier Physics Framework is the overarching research program developed by David E. Blackwell. ODIM, QSTF, the Hillbilly TOE Foundry, closure and response benchmarks, Holagraph architectures, warp/resonance research and related projects are interconnected components. The manuscript is one component of that continuing program, not a claim of a completed unified physical theory.

## Start here''',1)
 readme=readme.replace('`history/v2.0/` preserves the prior paper and release metadata.','`history/v2.1/` preserves the immediately preceding manuscript and release metadata; `history/v2.0/` preserves the earlier snapshot.')
 readme+='\n## Version 2.2 change\n\nThe author-supplied overarching-framework description and all nine component categories appear in Section 1.1. The title and surrounding terminology now consistently use The Hillbilly Frontier Physics Framework. The single-author statements from v2.1, all 187 display equations, the bibliography and the inherited research code/results are preserved. See `revision_summary.md` and `revision_v2.2.patch`.\n'
 latex=old.read(ROOT+'LATEX_README.md').decode().replace('version 2.1','version 2.2').replace('v2.0 manuscript','v2.1 manuscript').replace('v2.1 `scripts/','v2.2 `scripts/')
 (P/'README.md').write_text(readme);(P/'LATEX_README.md').write_text(latex);(P/'revision_summary.md').write_text(SUMMARY)
 for ext in ['md','docx','pdf','tex']:mapping['paper/full_paper.'+ext]=('file',P/('full_paper.'+ext))
 for name in ['README.md','LATEX_README.md','revision_summary.md','revision_checks.json','revision_v2.2.patch','document_checks.json']:mapping[name]=('file',P/name)
 for p in (P/'scripts').glob('*'):
  if p.is_file():mapping[str(p)]=('file',p)
 for name in ['pandoc_build.log','word_validation.log','pdf_build.log','latex_export.log','latex_parse.log']:
  if (P/name).exists():mapping['document_build_logs/'+name]=('file',P/name)
 scientific=[n[len(ROOT):] for n in old.namelist() if n.startswith(ROOT+'co-scientist-outputs/') or n.startswith(ROOT+'apps/') or n.startswith(ROOT+'.academia-profile/')]
 assert all(mapping[n]==('old',ROOT+n) for n in scientific)
 checks=json.loads((P/'revision_checks.json').read_text());checks['inherited_scientific_payload_files_byte_preserved']=len(scientific)
 (P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
 def data(value):return old.read(value[1]) if value[0]=='old' else value[1].read_bytes()
 for name in ['MANIFEST.json','SHA256SUMS']:mapping.pop(name,None)
 entries=[{'path':arc,'bytes':len(b),'sha256':sha(b)} for arc,value in sorted(mapping.items()) for b in [data(value)]]
 manifest={'format_version':1,'revision':'2.2','scope':'Distributed payload excluding this manifest and SHA256SUMS to avoid self-reference.','base_archive_sha256':sha(BASE.read_bytes()),'files':entries}
 (P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
 (P/'SHA256SUMS').write_text(''.join(e['sha256']+'  '+e['path']+'\n' for e in entries)+sha((P/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n')
 mapping['MANIFEST.json']=('file',P/'MANIFEST.json');mapping['SHA256SUMS']=('file',P/'SHA256SUMS')
 target=P/'full_program_paper_and_code_v2.2.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for arc,value in sorted(mapping.items()):
   assert not arc.startswith('/') and '..' not in Path(arc).parts and not arc.startswith('uploads/')
   z.writestr(ROOT+arc,data(value))
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
 for e in entries:assert sha(z.read(ROOT+e['path']))==e['sha256']
 with tempfile.TemporaryDirectory(prefix='frontier-v22-extract-') as temp:
  z.extractall(temp)
  verified=subprocess.run(['python3','verify_integrity.py'],cwd=Path(temp)/ROOT,capture_output=True,text=True,check=True)
report={'revision':'2.2','created_at':datetime.now(timezone.utc).isoformat(),'archive_bytes':target.stat().st_size,'archive_sha256':sha(target.read_bytes()),'payload_files':len(entries),'CRC_pass':True,'all_payload_hashes_match':True,'extracted_integrity_check':json.loads(verified.stdout),'inherited_scientific_payload_files_byte_preserved':len(scientific),'reserved_measurement_bodies_included':False,'LaTeX_included':True,'LaTeX_compiled':False}
(P/'archive_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
