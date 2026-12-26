"""Build Word and PDF copies of the manuscript. No scientific data are accessed."""
from pathlib import Path
import json,subprocess,tempfile,shutil
P=Path(__file__).resolve().parent.parent
text=(P/'research_program_paper.md').read_text();title=text.splitlines()[0][2:]
with tempfile.TemporaryDirectory(prefix='odim-manuscript-') as temp:
 t=Path(temp);ref=t/'reference.docx';src=t/'manuscript.md'
 subprocess.run(['node',str(P/'scripts/make_reference.cjs'),str(ref)],check=True)
 yaml='---\ntitle: '+json.dumps(title)+'\nauthor: "David E. Blackwell"\ndate: "Working manuscript | 17 November 2026 | Version 1.0"\n---\n\n'
 prefix='Hillbilly Storm Chasers Research Division  \nORCID: 0009-0001-8447-9113\n\n'
 src.write_text(yaml+prefix+text[text.index('*Draft attribution'):])
 docx=P/'research_program_paper.docx'
 subprocess.run(['pandoc',str(src),'--from=markdown+tex_math_dollars','--to=docx','--standalone','--reference-doc='+str(ref),'--output='+str(docx)],check=True)
 subprocess.run(['python3','/opt/cos/skills/docx/scripts/office/validate.py',str(docx)],check=True)
 subprocess.run(['python3','/opt/cos/skills/docx/scripts/office/soffice.py','--headless','--convert-to','pdf','--outdir',str(t),str(docx)],check=True)
 pdf=t/'research_program_paper.pdf'
 if not pdf.exists():raise RuntimeError('PDF conversion did not produce an output')
 shutil.copyfile(pdf,P/'research_program_paper.pdf')
print('Built and validated Word and PDF manuscripts.')
