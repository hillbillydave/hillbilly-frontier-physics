"""Create a new Word/PDF draft; no old documents are edited."""
from pathlib import Path
import subprocess,tempfile,shutil,json,zipfile,re
from lxml import etree
from pypdf import PdfReader
P=Path(__file__).parent.parent
subprocess.run(['python3',str(P/'scripts/assemble_manuscript.py')],check=True)
with tempfile.TemporaryDirectory(prefix='full-program-docs-') as temp:
 t=Path(temp);ref=t/'reference.docx';src=t/'paper.md';text=(P/'full_paper.md').read_text();title=text.splitlines()[0][2:]
 subprocess.run(['node',str(P/'scripts/make_reference.cjs'),str(ref)],check=True)
 # Metadata supplies a clean title and generated table of contents.
 titleblock='---\ntitle: '+json.dumps(title)+'\nauthor: "David E. Blackwell"\ndate: "18 November 2026 | Full working draft v2.0"\n---\n\n'
 start=text.index('*Draft for human')
 src.write_text(titleblock+'Hillbilly Storm Chasers Research Division  \nORCID: 0009-0001-8447-9113\n\n'+text[start:])
 doc=P/'full_paper.docx'
 result=subprocess.run(['pandoc',str(src),'--from=markdown+tex_math_dollars','--to=docx','--standalone','--toc','--toc-depth=2','--reference-doc='+str(ref),'--output='+str(doc)],capture_output=True,text=True,check=True)
 (P/'pandoc_build.log').write_text(result.stdout+result.stderr)
 if 'Could not convert TeX math' in result.stderr:raise RuntimeError('Unconverted math remains; see pandoc_build.log')
 validator=Path('/opt/cos/skills/docx/scripts/office/validate.py')
 validation_pass=None
 if validator.exists():
  valid=subprocess.run(['python3',str(validator),str(doc)],capture_output=True,text=True)
  (P/'word_validation.log').write_text(valid.stdout+valid.stderr)
  if valid.returncode:raise RuntimeError('Word validation failed; see word_validation.log')
  validation_pass=True
 else:
  (P/'word_validation.log').write_text('Optional Co-scientist schema validator unavailable; not run.\n')
 lo=subprocess.run(['soffice','-env:UserInstallation=file://'+str(t/'lo-profile'),'--headless','--convert-to','pdf','--outdir',str(t),str(doc)],capture_output=True,text=True,check=True)
 (P/'pdf_build.log').write_text(lo.stdout+lo.stderr)
 pdf=t/'full_paper.pdf'
 if not pdf.exists():raise RuntimeError('PDF not produced')
 shutil.copyfile(pdf,P/'full_paper.pdf')
with zipfile.ZipFile(P/'full_paper.docx') as z:
 tree=etree.fromstring(z.read('word/document.xml'));ns={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math','w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 math=len(tree.findall('.//m:oMath',ns));paras=len(tree.findall('.//w:p',ns))
reader=PdfReader(P/'full_paper.pdf')
record={'words_including_references':len(re.findall(r'\S+',text)),'markdown_display_math_blocks':text.count('$$')//2,'native_Word_math_objects':math,'Word_paragraphs':paras,'PDF_pages':len(reader.pages),'Word_schema_validation_pass':validation_pass,'pandoc_warnings':result.stderr,'PDF_encrypted':reader.is_encrypted,'layout_limit':'Structure and schema checked; no page-image layout certification claimed.'}
(P/'document_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
