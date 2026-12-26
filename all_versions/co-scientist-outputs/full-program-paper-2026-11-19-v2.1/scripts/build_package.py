"""Repackage the frozen full release with the v2.1 paper and LaTeX source."""
from pathlib import Path
import zipfile,json,hashlib,tempfile,subprocess
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
BASE=Path('co-scientist-outputs/full-program-paper-2026-11-18/full_program_paper_and_code.zip')
ROOT='hillbilly_frontier_full_program/'
def sha(b):return hashlib.sha256(b).hexdigest()
LATEX='''# LaTeX source — version 2.1

`full_paper.tex` is a standalone manuscript with its full bibliography embedded. It requires no separate `.bib`, image files or custom style files. The corresponding PDF and Word reading copies are also included.

## Compile

Use **LuaLaTeX** (recommended) or XeLaTeX, not pdfLaTeX, because the prose contains Unicode mathematical characters. A normal full TeX Live or MiKTeX installation with the generated standard packages is needed. The source selects DejaVu Serif, DejaVu Sans Mono and Latin Modern Math; install those fonts or change the font names in the preamble to locally available Unicode fonts.

From the folder containing `full_paper.tex`:

```bash
lualatex -interaction=nonstopmode -halt-on-error full_paper.tex
lualatex -interaction=nonstopmode -halt-on-error full_paper.tex
```

Two runs populate cross-references and the table of contents. On Overleaf, upload the standalone `.tex`, set it as the main document and select LuaLaTeX.

## Verification and limits

The source was exported and parsed back with Pandoc, preserving all 187 display equations. No TeX compiler is installed in the production environment, so **LaTeX compilation and its resulting page layout have not been tested**. The supplied PDF was generated from the revised Word document through LibreOffice; it is not represented as a LaTeX-compiled PDF. Generated LaTeX page count and layout may differ.

To rebuild all formats from the preserved v2.0 manuscript, run the v2.1 `scripts/build_documents.py` entry point identified in the main README. This exports the `.tex` without requiring a TeX compiler. Bibliographic source titles and original source credits remain unchanged.
'''
SUMMARY='''# Version 2.1 — authorship and narrative revision

**Author and Framework Developer: David E. Blackwell**  
**Date: 19 November 2026**

The manuscript now identifies the Unified Frontier Framework and associated ODIM program as David E. Blackwell's single-author research program. The introduction and declarations explicitly locate the closure architecture, benchmark sequence, theorem roadmap, selected mathematical structures and final interpretations within that program.

Plural author voice and language suggesting separate external authors of the framework's testing or revisions were replaced with framework-centered mathematical descriptions. Counterexamples, unsuccessful constructions, verification and theorem refinement are presented as internal development stages. Specific source credits, including the cited Beardsley studies, remain limited to those sources and do not imply framework co-development. AI assistance is disclosed as computational/editorial tool use, not authorship.

All 187 display equations and the complete bibliography are unchanged from v2.0. Existing research code, numerical records, scientific limitations, counterexamples and reserved-data restrictions are preserved. The ten-component research rerun report is the original 18 November record, not a claimed new test run on 19 November.

The release adds standalone LaTeX source with an embedded bibliography and compilation instructions. It was structurally parsed but not compiler-tested here. The supplied PDF is the Word/LibreOffice version. The earlier release remains unchanged in the workspace; frozen records in this package retain their historical wording.
'''
with zipfile.ZipFile(BASE) as old:
 assert old.testzip() is None
 mapping={n[len(ROOT):]:('old',n) for n in old.namelist() if not n.endswith('/')}
 for key in ['paper/full_paper.md','paper/full_paper.docx','paper/full_paper.pdf','README.md','document_checks.json','MANIFEST.json','SHA256SUMS']:
  mapping['history/v2.0/'+key]=mapping[key]
 previous_readme=old.read(ROOT+'README.md').decode()
 readme=previous_readme.replace('Version 2.0 · 18 November 2026','Version 2.1 · 19 November 2026').replace('co-scientist-outputs/full-program-paper-2026-11-18/scripts/build_documents.py','co-scientist-outputs/full-program-paper-2026-11-19-v2.1/scripts/build_documents.py').replace('co-scientist-outputs/full-program-paper-2026-11-18/','co-scientist-outputs/full-program-paper-2026-11-19-v2.1/')
 readme=readme.replace('- `paper/full_paper.md`: text source.','- `paper/full_paper.md`: text source.\n- `paper/full_paper.tex`: standalone LaTeX source, full bibliography embedded.\n- `LATEX_README.md`: LuaLaTeX/Overleaf instructions and compiler-testing limits.\n- `revision_summary.md`: authorship/narrative changes and unchanged mathematical scope.\n- `revision_checks.json` and `revision_v2.1.patch`: equation/reference preservation and the exact manuscript diff.')
 readme=readme.replace('exact fresh rerun commands, statuses and limitations','original 18 November rerun commands, statuses and limitations')
 readme=readme.replace('The fresh report also covers','The preserved 18 November report also covers')
 readme=readme.replace("David E. Blackwell's attribution is carried from the earlier working draft. Joint resonance/field work credits Ian Beardsley. Authorship and declarations require human approval.","David E. Blackwell is the Author and Framework Developer of this single-author research program. Framework development, adopted definitions, benchmark choices, theorem hierarchy and interpretations are his responsibility. Specific Beardsley source credits and computational/editorial tool-use disclosure do not imply co-development of the framework. Funding and competing-interest statements still require author completion.")
 readme+='''\n## Current manuscript versus frozen development records\n\n`paper/` contains the current v2.1 manuscript in all four formats. `history/v2.0/` preserves the prior paper and release metadata. Older manuscripts and component records throughout the package retain their original wording and hashes; they are provenance records, not the current authorship statement. The editorial revision does not rewrite original publications, source credits, mathematical results or historical test outputs.\n\nAll 187 display equations and the complete bibliography match v2.0 exactly. Existing research-code and result payloads are byte-preserved. The original ten-component test record is carried forward with its original date; this prose revision is not presented as a new scientific test run.\n\n**LaTeX:** use `LATEX_README.md`. No TeX compiler is available here. The `.tex` passed structural parsing, but compilation and LaTeX layout remain untested. The supplied PDF was produced through the Word/LibreOffice pipeline.\n'''
 (P/'README.md').write_text(readme);(P/'LATEX_README.md').write_text(LATEX);(P/'revision_summary.md').write_text(SUMMARY)
 for ext in ['md','docx','pdf','tex']:mapping['paper/full_paper.'+ext]=('file',P/('full_paper.'+ext))
 names=['README.md','LATEX_README.md','revision_summary.md','revision_checks.json','revision_v2.1.patch','document_checks.json']
 for name in names:mapping[name]=('file',P/name)
 for p in (P/'scripts').glob('*'):
  if p.is_file():mapping[str(p)]=('file',p)
 for name in ['pandoc_build.log','word_validation.log','pdf_build.log','latex_export.log','latex_parse.log']:
  if (P/name).exists():mapping['document_build_logs/'+name]=('file',P/name)
 # Verify that every original scientific source/result member retains its bytes.
 scientific=[n[len(ROOT):] for n in old.namelist() if n.startswith(ROOT+ 'co-scientist-outputs/') or n.startswith(ROOT+'apps/') or n.startswith(ROOT+'.academia-profile/')]
 assert all(mapping[n]==('old',ROOT+n) for n in scientific)
 checks=json.loads((P/'revision_checks.json').read_text());checks['inherited_scientific_payload_files_byte_preserved']=len(scientific)
 (P/'revision_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
 def data(value):return old.read(value[1]) if value[0]=='old' else value[1].read_bytes()
 for name in ['MANIFEST.json','SHA256SUMS']:mapping.pop(name,None)
 entries=[{'path':arc,'bytes':len(b),'sha256':sha(b)} for arc,value in sorted(mapping.items()) for b in [data(value)]]
 manifest={'format_version':1,'revision':'2.1','scope':'Distributed payload excluding this manifest and SHA256SUMS to avoid self-reference.','base_archive_sha256':sha(BASE.read_bytes()),'files':entries}
 (P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
 (P/'SHA256SUMS').write_text(''.join(e['sha256']+'  '+e['path']+'\n' for e in entries)+sha((P/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n')
 mapping['MANIFEST.json']=('file',P/'MANIFEST.json');mapping['SHA256SUMS']=('file',P/'SHA256SUMS')
 target=P/'full_program_paper_and_code_v2.1.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for arc,value in sorted(mapping.items()):
   assert not arc.startswith('/') and '..' not in Path(arc).parts and not arc.startswith('uploads/')
   z.writestr(ROOT+arc,data(value))
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None
 assert len(set(z.namelist()))==len(z.namelist())
 for e in entries:assert sha(z.read(ROOT+e['path']))==e['sha256']
 with tempfile.TemporaryDirectory(prefix='frontier-v21-extract-') as temp:
  z.extractall(temp)
  verified=subprocess.run(['python3','verify_integrity.py'],cwd=Path(temp)/ROOT,capture_output=True,text=True,check=True)
report={'revision':'2.1','created_at':datetime.now(timezone.utc).isoformat(),'archive_bytes':target.stat().st_size,'archive_sha256':sha(target.read_bytes()),'payload_files':len(entries),'CRC_pass':True,'all_payload_hashes_match':True,'extracted_integrity_check':json.loads(verified.stdout),'inherited_scientific_payload_files_byte_preserved':len(scientific),'reserved_measurement_bodies_included':False,'LaTeX_included':True,'LaTeX_compiled':False}
(P/'archive_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
