"""Build v4.8.1 directly from included Markdown; no sibling-edition assembler required."""
from pathlib import Path
import subprocess,tempfile,json,zipfile,re,shutil,os
from lxml import etree
from pypdf import PdfReader
P=Path(__file__).resolve().parent.parent
# The released Markdown is the format-build input; do not reconstruct it from another edition.
assert (P/'full_paper.md').is_file()
valid=None
with tempfile.TemporaryDirectory(prefix='frontier-v481-docs-') as temp:
 t=Path(temp);ref=t/'reference.docx';src=t/'paper.md';text=(P/'full_paper.md').read_text();title=text.splitlines()[0][2:]
 subprocess.run(['node',str(P/'scripts/make_reference.cjs'),str(ref)],check=True)
 front='---\ntitle: '+json.dumps(title)+'\nauthor: "David E. Blackwell"\ndate: "20 November 2026 (UTC) | Unified Theorem Program Edition v4.8.1"\n---\n\n'
 src.write_text(front+'**Author and Framework Developer: David E. Blackwell**  \nHillbilly Storm Chasers Research Division  \nORCID: 0009-0001-8447-9113\n\n'+text[text.index('*Single-author working manuscript.'):])
 run=subprocess.run(['pandoc',str(src),'--from=markdown+tex_math_dollars-fancy_lists','--to=docx','--standalone','--toc','--toc-depth=2','--reference-doc='+str(ref),'--output='+str(P/'full_paper.docx')],capture_output=True,text=True,check=True)
 (P/'pandoc_build.log').write_text(run.stdout+run.stderr)
 if 'Could not convert TeX math' in run.stderr:raise RuntimeError('Unconverted mathematics')
 # Pandoc orders matrix-column properties as mcJc,count; OOXML requires
 # count,mcJc (CT_MCPr in shared-math.xsd). Reorder only these properties,
 # preserving every mathematical symbol and native matrix structure.
 with zipfile.ZipFile(P/'full_paper.docx') as z:members=[(i,z.read(i.filename)) for i in z.infolist()]
 document=etree.fromstring(dict((i.filename,b) for i,b in members)['word/document.xml'])
 mns='http://schemas.openxmlformats.org/officeDocument/2006/math';matrix_repairs=0;plain_text_repairs=0
 for properties in document.findall('.//{'+mns+'}mcPr'):
  for count_node in properties.findall('{'+mns+'}count'):
   if properties.index(count_node)!=0:
    properties.remove(count_node);properties.insert(0,count_node);matrix_repairs+=1
 # CT_RPR permits normal text (nor) OR script/style, not both.
 # Pandoc emits redundant plain sty=p beside nor for display-math text.
 for properties in document.findall('.//{'+mns+'}rPr'):
  if properties.find('{'+mns+'}nor') is not None:
   for style in properties.findall('{'+mns+'}sty'):
    if style.get('{'+mns+'}val')!='p':raise RuntimeError('Unexpected nonplain style with normal math text')
    properties.remove(style);plain_text_repairs+=1
 if matrix_repairs or plain_text_repairs:
  fixed=t/'math-properties-fixed.docx'
  with zipfile.ZipFile(fixed,'w') as z:
   for info,payload in members:z.writestr(info,etree.tostring(document,xml_declaration=True,encoding='UTF-8',standalone=True) if info.filename=='word/document.xml' else payload)
  shutil.move(fixed,P/'full_paper.docx')
 validator=Path(os.environ.get('COS_WORD_VALIDATOR','/opt/cos/skills/docx/scripts/office/validate.py'))
 if validator.is_file():
  valid=subprocess.run(['python3',str(validator),str(P/'full_paper.docx')],capture_output=True,text=True)
  (P/'word_validation.log').write_text(valid.stdout+valid.stderr)
  if valid.returncode:raise RuntimeError('Word schema validation failed')
 else:
  # Parsing is portable. Full schema validation is optional and is never claimed when skipped.
  (P/'word_validation.log').write_text('OOXML XML parsed and math property order repaired; optional full schema validator unavailable.\n')
 subprocess.run(['python3',str(P/'scripts/render_pdf.py')],check=True)
 latex=subprocess.run(['pandoc',str(src),'--from=markdown+tex_math_dollars-fancy_lists','--to=latex','--standalone','--toc','--toc-depth=2','--top-level-division=section','--pdf-engine=lualatex','-V','documentclass=article','-V','fontsize=11pt','-V','geometry=margin=1in','-V','mainfont=DejaVu Serif','-V','monofont=DejaVu Sans Mono','-V','mathfont=Latin Modern Math','--output='+str(P/'full_paper.tex')],capture_output=True,text=True,check=True)
 (P/'latex_export.log').write_text(latex.stdout+latex.stderr)
 parsed=subprocess.run(['pandoc',str(P/'full_paper.tex'),'--from=latex','--to=json'],capture_output=True,text=True,check=True)
 (P/'latex_parse.log').write_text(parsed.stderr)
 ast=json.loads(parsed.stdout)
 def maths(obj):
  if isinstance(obj,dict):return ([obj] if obj.get('t')=='Math' else [])+sum((maths(v) for v in obj.values()),[])
  if isinstance(obj,list):return sum((maths(v) for v in obj),[])
  return []
 items=maths(ast);display=sum(x['c'][0]['t']=='DisplayMath' for x in items)
with zipfile.ZipFile(P/'full_paper.docx') as z:
 tree=etree.fromstring(z.read('word/document.xml'));ns={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
 native=len(tree.findall('.//m:oMath',ns));native_display=len(tree.findall('.//m:oMathPara',ns))
tex=(P/'full_paper.tex').read_text()
record={'revision':'4.8.1','words_including_references':len(re.findall(r'\S+',text)),'parts':7,'main_chapters':25,'appendices':15,'markdown_display_math_blocks':text.count('$$')//2,'native_Word_math_objects':native,'native_Word_display_math_objects':native_display,'native_Word_inline_math_objects':native-native_display,'all_math_native_in_Word':native==len(items),'Word_explanatory_prose_callouts':0,'Word_matrix_property_order_repairs':matrix_repairs,'Word_redundant_plain_text_property_repairs':plain_text_repairs,'Word_schema_validation_pass':(valid.returncode==0 if valid is not None else None),'Word_schema_validator_optional':True,'pandoc_math_warnings':run.stderr,'PDF_pages':len(PdfReader(P/'full_paper.pdf').pages),'LaTeX_standalone':all(x in tex for x in [r'\documentclass',r'\begin{document}',r'\end{document}']),'LaTeX_Pandoc_parse_pass':True,'LaTeX_roundtrip_display_math_count':display,'LaTeX_roundtrip_total_math_count':len(items),'LaTeX_compiled':False,'LaTeX_engine_recommended':'LuaLaTeX','LaTeX_bibliography':'Embedded; no separate BibTeX database required.','PDF_production':'Pandoc HTML + self-contained MathJax SVG + WeasyPrint; no viewer-side JavaScript.','layout_limit':'Schema, structure and mathematical conversion checked; not a full page-by-page visual certification.','full_research_code_zip_created':False}
record.update(json.loads((P/'license_attachment_checks.json').read_text()))
record['Word_Markdown_TeX_license_delivery']='Application notice in document; complete original license supplied as separate PDF, not embedded as editable text.'
assert record['all_math_native_in_Word'] and record['markdown_display_math_blocks']==display and native_display==display
(P/'document_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
