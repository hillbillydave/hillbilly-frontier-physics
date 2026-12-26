"""Build the v3.2 incremental checkpoint monograph as Word, PDF and standalone LaTeX."""
from pathlib import Path
import subprocess,tempfile,shutil,json,zipfile,re
from lxml import etree
from pypdf import PdfReader
P=Path(__file__).resolve().parent.parent
subprocess.run(['python3',str(P/'scripts/assemble_monograph.py')],check=True)
with tempfile.TemporaryDirectory(prefix='frontier-v32-docs-') as temp:
 t=Path(temp);ref=t/'reference.docx';src=t/'paper.md';text=(P/'full_paper.md').read_text();title=text.splitlines()[0][2:]
 subprocess.run(['node',str(P/'scripts/make_reference.cjs'),str(ref)],check=True)
 titleblock='---\ntitle: '+json.dumps(title)+'\nauthor: "David E. Blackwell"\ndate: "19 November 2026 | Checkpoint monograph v3.2"\n---\n\n'
 start=text.index('*Single-author working manuscript.')
 src.write_text(titleblock+'**Author and Framework Developer: David E. Blackwell**  \nHillbilly Storm Chasers Research Division  \nORCID: 0009-0001-8447-9113\n\n'+text[start:])
 # The closing boxed research question is prose, not an equation. Render it as
 # an editable bordered Word paragraph; Pandoc's gathered-text OMML is invalid.
 question=re.search(r'\$\$\s*\\boxed\{\\begin\{gathered\}.*?\\end\{gathered\}\}\s*\$\$',src.read_text(),re.S)
 assert question is not None
 src_word=t/'paper-word.md'
 src_word.write_text(src.read_text().replace(question.group(0),'::: {custom-style="T4Question"}\n\nWhy should physical source operators align with modular energy strongly enough to support informational state reduction?\n\n:::',1))
 doc=P/'full_paper.docx'
 run=subprocess.run(['pandoc',str(src_word),'--from=markdown+tex_math_dollars-fancy_lists','--to=docx','--standalone','--toc','--toc-depth=2','--reference-doc='+str(ref),'--output='+str(doc)],capture_output=True,text=True,check=True)
 (P/'pandoc_build.log').write_text(run.stdout+run.stderr)
 if 'Could not convert TeX math' in run.stderr:raise RuntimeError('Unconverted mathematics')
 validator=Path('/opt/cos/skills/docx/scripts/office/validate.py');validation_pass=None
 if validator.exists():
  valid=subprocess.run(['python3',str(validator),str(doc)],capture_output=True,text=True)
  (P/'word_validation.log').write_text(valid.stdout+valid.stderr)
  if valid.returncode:raise RuntimeError('Word schema validation failed')
  validation_pass=True
 subprocess.run(['python3',str(P/'scripts/render_pdf.py')],check=True)
 tex=subprocess.run(['pandoc',str(src),'--from=markdown+tex_math_dollars-fancy_lists','--to=latex','--standalone','--toc','--toc-depth=2','--top-level-division=section','--pdf-engine=lualatex','-V','documentclass=article','-V','fontsize=11pt','-V','geometry=margin=1in','-V','mainfont=DejaVu Serif','-V','monofont=DejaVu Sans Mono','-V','mathfont=Latin Modern Math','--output='+str(P/'full_paper.tex')],capture_output=True,text=True,check=True)
 (P/'latex_export.log').write_text(tex.stdout+tex.stderr)
 # Parsing is a syntax/structure check, not TeX compilation or PDF layout testing.
 parsed=subprocess.run(['pandoc',str(P/'full_paper.tex'),'--from=latex','--to=json'],capture_output=True,text=True,check=True)
 (P/'latex_parse.log').write_text(parsed.stderr)
 ast=json.loads(parsed.stdout)
 def count_display(obj):
  if isinstance(obj,dict):return (1 if obj.get('t')=='Math' and obj.get('c',[{}])[0].get('t')=='DisplayMath' else 0)+sum(count_display(v) for v in obj.values())
  if isinstance(obj,list):return sum(count_display(v) for v in obj)
  return 0
 count=count_display(ast)
 def count_math(obj):
  if isinstance(obj,dict):return int(obj.get('t')=='Math')+sum(count_math(v) for v in obj.values())
  if isinstance(obj,list):return sum(count_math(v) for v in obj)
  return 0
 total_math=count_math(ast)
with zipfile.ZipFile(P/'full_paper.docx') as z:
 tree=etree.fromstring(z.read('word/document.xml'));ns={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'};math=len(tree.findall('.//m:oMath',ns))
textext=(P/'full_paper.tex').read_text()
record={'revision':'3.2','words_including_references':len(re.findall(r'\S+',text)),'markdown_display_math_blocks':text.count('$$')//2,'native_Word_math_objects':math,'PDF_pages':len(PdfReader(P/'full_paper.pdf').pages),'Word_schema_validation_pass':validation_pass,'pandoc_math_warnings':run.stderr,'LaTeX_standalone':r'\documentclass' in textext and r'\begin{document}' in textext and r'\end{document}' in textext,'LaTeX_Pandoc_parse_pass':True,'LaTeX_roundtrip_display_math_count':count,'LaTeX_compiled':False,'LaTeX_engine_recommended':'LuaLaTeX','LaTeX_bibliography':'Embedded in full_paper.tex; no separate BibTeX database needed.','PDF_production':'Pandoc HTML + MathJax SVG + WeasyPrint, not a compiled LaTeX PDF.','layout_limit':'Schema, structure and SVG conversion checks; not a full page-by-page layout certification.'}
record['LaTeX_roundtrip_total_math_count']=total_math
record['Word_explanatory_prose_callouts']=1
record['native_Word_display_math_objects']=count-1
record['native_inline_math_objects']=math-(count-1)
assert math+1==total_math and record['markdown_display_math_blocks']==count
(P/'document_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
