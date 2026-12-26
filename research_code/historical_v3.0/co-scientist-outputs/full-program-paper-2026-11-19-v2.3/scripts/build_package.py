"""Preserve the complete v2.2 payload and package the v2.3 manuscript clarification."""
from pathlib import Path
import zipfile,json,hashlib,tempfile,subprocess
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-19-v2.2/full_program_paper_and_code_v2.2.zip')
ROOT='hillbilly_frontier_full_program/'
def sha(b):return hashlib.sha256(b).hexdigest()
SUMMARY='''# Version 2.3 — certificate scope, alignment and checkpoint organization

**Author and Framework Developer: David E. Blackwell.**  
**Date: 19 November 2026**

- **Section 12.5:** the certificate statement itself now specifies the instantaneous-rate reset model. Arbitrary measurable histories are model inputs, not a derivation that a microscopic Markovian bath can follow arbitrarily rapid physical driving.
- **Section 12.6:** the mixed convention Delta <= delta_rel D_red + epsilon_abs supplies a nonsingular error-reporting criterion at scalar zeros. The absolute entropy budget must be fixed before evaluation; this is not a newly proved certificate for sign-changing histories.
- **Section 12.7:** a derivation target now calls for a microscopic model that fixes M and the reference construction that fixes K, then computes the rate law and covariance. The status table explicitly says the source operator is an input.
- **Notation:** the curvature norm, nonzero-E condition and both negative exponents are typeset as native mathematics. The short fixture heading and scalar-zero sentence were rewritten. The v2.2 Markdown already had correct negative exponents and no duplicated 'there' fragment; native mathematics removes export ambiguity rather than changing those numerical results.
- **Organization:** Part I contains framework foundations and controlled response; Part II separates Sections 13–15 as supplementary checkpoint/reproducibility/provenance material; Part III contains applications and synthesis. Section and equation numbering are retained.

All 187 original display equations and the bibliography are unchanged. Five inline math expressions improve notation and state the new error-reporting convention. Benchmark dynamics, source assumptions, executable research code, result records and reserved-data restrictions are preserved. The original ten-component research rerun report retains its 18 November date; this revision does not claim a new research test run or a derived microscopic bath law.

The package includes PDF, Word, Markdown, standalone LaTeX, inherited code/notebooks/results, previous manuscript snapshots, exact diffs and verified integrity hashes. The PDF exporter was replaced after spot checks exposed missing equations and disrupted table layout in the old DOCX-import path. The new reading copy uses semantic HTML, 192 self-contained MathJax SVG expressions and WeasyPrint; targeted pages were visually checked. Equation-label paragraphs are exported literally rather than interpreted as ordered lists. LaTeX was structurally parsed but not compiler-tested here. Prior releases remain unchanged.
'''
with zipfile.ZipFile(BASE) as old:
 assert old.testzip() is None
 mapping={n[len(ROOT):]:('old',n) for n in old.namelist() if not n.endswith('/')}
 for key in ['paper/full_paper.md','paper/full_paper.docx','paper/full_paper.pdf','paper/full_paper.tex','README.md','LATEX_README.md','revision_summary.md','revision_checks.json','document_checks.json','MANIFEST.json','SHA256SUMS']:
  mapping['history/v2.2/'+key]=mapping[key]
 readme=old.read(ROOT+'README.md').decode().split('\n## Current manuscript versus frozen development records')[0]
 readme=readme.replace('v2.2','v2.3').replace('Version 2.2','Version 2.3').replace('authorship/narrative changes and unchanged mathematical scope','certificate scope, alignment and checkpoint-organization changes')
 readme=readme.replace('This needs Pandoc, Node with `docx`, LibreOffice, `lxml` and `pypdf`.','This needs Pandoc, Node with `docx` and `mathjax-full`, WeasyPrint with its system Pango libraries, `lxml` and `pypdf`. Additional rendering dependencies are recorded in `apps/manuscript-export-support/`.')
 readme+='''\n## Current manuscript versus frozen development records

`paper/` contains the current v2.3 manuscript in PDF, Word, Markdown and LaTeX. `history/v2.2/` contains the preceding manuscript and metadata; earlier snapshots remain under their own historical paths. Old source records retain their original wording and hashes, rather than being rewritten as current scientific claims.

Part I contains the framework foundations and controlled-response argument. Part II clearly separates Sections 13–15 as supplementary checkpoint material: radial replacements, software verification and archival access history. Part III contains applications, research priorities and synthesis. Original section numbers remain usable.

The certificate now states its instantaneous-rate assumption in the theorem text. The source-selection mechanism remains open. Near scalar zeros, the added mixed absolute/relative error convention is a proposed reporting rule with a prespecified absolute entropy budget, not a certificate proved for an arbitrary sign-changing history. See `revision_summary.md` and `revision_v2.3.patch`.

All 187 display equations and the complete bibliography are unchanged. Existing scientific code/result payloads are byte-preserved. The original ten-component test record remains dated 18 November; it is not a new test run for this manuscript revision.

**LaTeX:** use `LATEX_README.md`. No TeX compiler is available here. The source was structurally parsed, but compilation and its layout are untested. The reading PDF uses semantic HTML, self-contained MathJax SVG and WeasyPrint to preserve equations and table structure. It is not a DOCX-import PDF. Targeted pages were visually checked; this is not a full page-by-page certification.
'''
 latex=old.read(ROOT+'LATEX_README.md').decode().replace('version 2.2','version 2.3').replace('v2.1 manuscript','v2.2 manuscript').replace('v2.2 `scripts/','v2.3 `scripts/').replace('preserving all 187 display equations','preserving all 187 display equations and the added inline notation')
 latex=latex.replace('The supplied PDF was generated from the revised Word document through LibreOffice; it is not represented as a LaTeX-compiled PDF.','The supplied PDF was generated from semantic HTML with self-contained MathJax SVG and WeasyPrint; it is not a LaTeX-compiled PDF.')
 (P/'README.md').write_text(readme);(P/'LATEX_README.md').write_text(latex);(P/'revision_summary.md').write_text(SUMMARY)
 for ext in ['md','docx','pdf','tex']:mapping['paper/full_paper.'+ext]=('file',P/('full_paper.'+ext))
 for name in ['README.md','LATEX_README.md','revision_summary.md','revision_checks.json','revision_v2.3.patch','document_checks.json','pdf_render_checks.json']:mapping[name]=('file',P/name)
 for p in Path('apps/manuscript-export-support').glob('*'):
  if p.is_file():mapping[str(p)]=('file',p)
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
 manifest={'format_version':1,'revision':'2.3','scope':'Distributed payload excluding this manifest and SHA256SUMS to avoid self-reference.','base_archive_sha256':sha(BASE.read_bytes()),'files':entries}
 (P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
 (P/'SHA256SUMS').write_text(''.join(e['sha256']+'  '+e['path']+'\n' for e in entries)+sha((P/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n')
 mapping['MANIFEST.json']=('file',P/'MANIFEST.json');mapping['SHA256SUMS']=('file',P/'SHA256SUMS')
 target=P/'full_program_paper_and_code_v2.3.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for arc,value in sorted(mapping.items()):
   assert not arc.startswith('/') and '..' not in Path(arc).parts and not arc.startswith('uploads/')
   z.writestr(ROOT+arc,data(value))
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
 for e in entries:assert sha(z.read(ROOT+e['path']))==e['sha256']
 with tempfile.TemporaryDirectory(prefix='frontier-v23-extract-') as temp:
  z.extractall(temp)
  verified=subprocess.run(['python3','verify_integrity.py'],cwd=Path(temp)/ROOT,capture_output=True,text=True,check=True)
report={'revision':'2.3','created_at':datetime.now(timezone.utc).isoformat(),'archive_bytes':target.stat().st_size,'archive_sha256':sha(target.read_bytes()),'payload_files':len(entries),'CRC_pass':True,'all_payload_hashes_match':True,'extracted_integrity_check':json.loads(verified.stdout),'inherited_scientific_payload_files_byte_preserved':len(scientific),'reserved_measurement_bodies_included':False,'LaTeX_included':True,'LaTeX_compiled':False}
(P/'archive_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
