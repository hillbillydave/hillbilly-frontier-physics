"""Render the reading PDF from semantic HTML with mathematical SVG, not DOCX import."""
from pathlib import Path
import base64,json,re,subprocess,tempfile,logging
from lxml import html,etree
from weasyprint import HTML,CSS
from importlib.metadata import version
from pypdf import PdfReader,PdfWriter
import hashlib
P=Path(__file__).resolve().parent.parent
CSS_TEXT='''
@page { size: Letter; margin: .72in .70in; @top-left {content:"HILLBILLY FRONTIER PHYSICS | THEOREM-DEVELOPMENT MONOGRAPH";font-family:DejaVu Sans;font-size:7pt;color:#555;} @bottom-right {content:"20 November 2026 | v4.8.1 | " counter(page);font-family:DejaVu Sans;font-size:8pt;color:#444;} }
html { font-family: "DejaVu Serif",serif;font-size:10pt;line-height:1.38;color:#111; }
body {margin:0;} p {margin:.55em 0;} h1,h2,h3,h4,h5 {font-family:"DejaVu Sans",sans-serif;line-height:1.2;break-after:avoid;}
h1 {font-size:17pt;margin:1em 0 .6em;} h1.title {font-size:21pt;} h2 {font-size:14pt;margin:1.1em 0 .5em;} h3 {font-size:11.6pt;margin:1em 0 .4em;} h4,h5 {font-size:10.5pt;margin:.8em 0 .3em;} h1:not(.title){break-before:page;}
header {text-align:left;} .author,.date {font-size:10pt;} nav#TOC {font-family:"DejaVu Sans",sans-serif;font-size:9pt;border-top:1px solid #bbb;border-bottom:1px solid #bbb;padding:6pt 0;margin:12pt 0;}
nav#TOC ul {list-style:none;padding-left:14pt;} nav#TOC>ul {padding-left:0;} nav#TOC a {color:#222;text-decoration:none;} a {color:#143e6b;text-decoration:none;overflow-wrap:anywhere;}
table {border-collapse:collapse;width:100%;font-size:8.5pt;margin:9pt 0;table-layout:auto;} thead{display:table-header-group;} tr{break-inside:avoid;} th,td {padding:4pt 5pt;text-align:left;vertical-align:top;border-bottom:.5pt solid #bbb;overflow-wrap:anywhere;} th{background:#edf1f5;border-top:.7pt solid #777;font-weight:bold;} table p{margin:0;}
code,pre {font-family:"DejaVu Sans Mono",monospace;font-size:8pt;} code {overflow-wrap:anywhere;} pre {white-space:pre-wrap;padding:6pt;background:#f4f4f4;}
span.math.display {display:block;text-align:center;margin:9pt 0;} span.math img{max-width:100%;} span.math.display img{height:auto;} ul,ol{padding-left:20pt;} li{margin:2pt 0;} blockquote{margin:8pt 18pt;}
'''
with tempfile.TemporaryDirectory(prefix='frontier-math-pdf-') as temp:
 t=Path(temp);raw=t/'paper.html';md=t/'paper.md';source=(P/'full_paper.md').read_text()
 title=source.splitlines()[0][2:]
 front='---\ntitle: '+json.dumps(title)+'\nauthor: "David E. Blackwell"\ndate: "20 November 2026 (UTC) | Unified Theorem Program Edition v4.8.1"\n---\n\n'
 md.write_text(front+'**Author and Framework Developer: David E. Blackwell**  \nHillbilly Storm Chasers Research Division  \nORCID: 0009-0001-8447-9113\n\n'+source[source.index('*Single-author working manuscript.'):])
 subprocess.run(['pandoc',str(md),'--from=markdown+tex_math_dollars-fancy_lists','--to=html5','--standalone','--mathjax','--toc','--toc-depth=2','--output='+str(raw)],check=True,capture_output=True,text=True)
 tree=html.fromstring(raw.read_text())
 for default_style in tree.xpath('//style | //link[@rel="stylesheet"]'):default_style.getparent().remove(default_style)
 nodes=tree.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]');items=[]
 for node in nodes:
  text=''.join(node.itertext());display='display' in node.get('class','').split()
  if (text.startswith('\\[') and text.endswith('\\]')) or (text.startswith('\\(') and text.endswith('\\)')):text=text[2:-2]
  items.append({'tex':text,'display':display})
 rendered=subprocess.run(['node',str(P/'scripts/render_math.cjs')],input=json.dumps(items),capture_output=True,text=True,check=True)
 svgs=json.loads(rendered.stdout);assert len(svgs)==len(nodes)
 # Keep short tables intact so binding an equation label cannot strand one data row.
 short_tables=0
 for table in tree.xpath('//table'):
  if len(table.xpath('.//tr'))<=6:
   table.set('style','break-inside:avoid');short_tables+=1
   caption=table.getprevious()
   if caption is not None and ' '.join(caption.itertext()).strip().startswith('Table '):
    caption.set('style',(caption.get('style','')+';break-after:avoid;').lstrip(';'))
 # Bind legacy equation labels to their preceding formula without changing source math.
 numbered=[]
 for label in tree.xpath('//p'):
  value=' '.join(label.itertext()).strip()
  if not re.fullmatch(r'\([0-9]+\)',value):continue
  previous=label.getprevious();between=[]
  while previous is not None and not previous.xpath('.//span[contains(@class,"math") and contains(@class,"display")]'):
   assert previous.tag=='p' and len(between)<4,(value,'Unexpected intervening structure')
   between.append(previous);previous=previous.getprevious()
  assert previous is not None,value
  number=int(value[1:-1]);numbered.append(number)
  for part in [previous,*between]:
   part.set('style',(part.get('style','')+';break-after:avoid;break-inside:avoid;').lstrip(';'))
  previous.set('data-equation-formula',str(number))
  label.set('style',(label.get('style','')+';break-before:avoid;').lstrip(';'))
  label.set('data-equation-label',str(number))
 assert numbered==list(range(1,33))
 for math_index,(node,svg) in enumerate(zip(nodes,svgs),1):
  element=etree.fromstring(svg.encode());width=element.get('width');height=element.get('height');style=element.get('style','')
  def emsize(value):
   m=re.fullmatch(r'([0-9.]+)ex',value or '')
   return str(float(m[1])/2)+'em' if m else value
  image=html.Element('img');image.set('src','data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode());image.set('alt',items[nodes.index(node)]['tex'])
  image.set('data-math-index',str(math_index))
  image.set('data-math-kind','display' if items[math_index-1]['display'] else 'inline')
  image.set('style','width:'+emsize(width)+';height:'+('auto' if items[nodes.index(node)]['display'] else emsize(height))+';'+style)
  tail=node.tail;node.clear();node.tail=tail;node.set('class','math '+('display' if items[nodes.index(node)]['display'] else 'inline'));node.append(image)
 toc=tree.xpath('//nav[@id="TOC"]');parts=tree.xpath('//h1[starts-with(normalize-space(.),"Part I.")]')
 if toc and parts:
  toc[0].getparent().remove(toc[0]);parts[0].addprevious(toc[0]);toc[0].set('style','break-before:page')
 # All mathematics is static SVG; no viewer-side script is necessary.
 for script in tree.xpath('//script'):script.getparent().remove(script)
 final=t/'static-paper.html';final.write_text(html.tostring(tree,encoding='unicode',method='html'))
 handler=logging.FileHandler(P/'pdf_build.log',mode='w');logging.getLogger('weasyprint').addHandler(handler)
 body=t/'manuscript-body.pdf'
 rendered_document=HTML(filename=str(final)).render(stylesheets=[CSS(string=CSS_TEXT)])
 formula_pages={};label_pages={};math_placements={}
 for page_index,page in enumerate(rendered_document.pages,1):
  for box in page._page_box.descendants():
   element=getattr(box,'element',None)
   if element is None:continue
   for attribute,target in [('data-equation-formula',formula_pages),('data-equation-label',label_pages)]:
    value=element.get(attribute)
    if value:target.setdefault(int(value),set()).add(page_index)
   index=element.get('data-math-index')
   if index and 'ReplacedBox' in type(box).__name__:
    math_placements[int(index)]={'math_AST_index':int(index),'PDF_page':page_index,'kind':element.get('data-math-kind'),'x_px':box.position_x,'y_px':box.position_y,'width_px':box.width,'height_px':box.height,'page_width_px':page.width}
 assert formula_pages.keys()==label_pages.keys()==set(numbered)
 assert all(formula_pages[n]==label_pages[n] and len(formula_pages[n])==1 for n in numbered),'A numbered formula/label split remains.'
 assert len(math_placements)==len(items)
 layout_record={'numbered_formula_labels_kept_together':True,'numbered_formula_label_pairs_checked':len(numbered),'short_tables_kept_together':short_tables,'all_math_images_placed':len(math_placements),'numbered_equation_PDF_pages':{str(k):list(v)[0] for k,v in formula_pages.items()},'math_placements':list(math_placements.values()),'scope':'WeasyPrint layout-box placement checks, not semantic proof or complete visual certification.'}
 (P/'math_layout_checks.json').write_text(json.dumps(layout_record,indent=2)+'\n')
 rendered_document.write_pdf(str(body))
 license_file=P/'LICENSE_IBPUL-X.1_original.pdf'
 assert license_file.is_file(),'The original license must accompany the format-build input.'
 assert hashlib.sha256(license_file.read_bytes()).hexdigest()=='ece1ccfe9064cde501091d69e9d63ad9b87a86b20a8a912c909ada946a1d2e29','Original license checksum differs.'
 main=PdfReader(body);attachment=PdfReader(license_file);writer=PdfWriter()
 writer.append(main);writer.append(attachment,outline_item='Original peaceful-use license — IBPUL-X.1 (23 pages)')
 writer.add_metadata({'/Title':title,'/Author':'David E. Blackwell','/Subject':'Unified Theorem Program Edition v4.8.1; original IBPUL-X.1 license appended unchanged in content.'})
 with (P/'full_paper.pdf').open('wb') as output:writer.write(output)
 combined=PdfReader(P/'full_paper.pdf')
 assert len(attachment.pages)==23 and len(combined.pages)==len(main.pages)+23
 for i,page in enumerate(attachment.pages):
  assert combined.pages[len(main.pages)+i].get_contents().get_data()==page.get_contents().get_data()
 attachment_record={'main_manuscript_pages':len(main.pages),'original_license_pages':23,'total_PDF_pages':len(combined.pages),'attachment_starts_at_PDF_page':len(main.pages)+1,'original_license_SHA256':hashlib.sha256(license_file.read_bytes()).hexdigest(),'appended_page_content_streams_unchanged':True,'standalone_license_is_byte_identical_copy':True}
 (P/'license_attachment_checks.json').write_text(json.dumps(attachment_record,indent=2)+'\n')
 record={'PDF_production':'Pandoc HTML + MathJax self-contained SVG + WeasyPrint','mathematical_SVG_objects':len(svgs),'display_equations':sum(x['display'] for x in items),'inline_math':sum(not x['display'] for x in items),'HTML_tables':len(tree.xpath('//table')),'viewer_JavaScript_required':False,'WeasyPrint_version':version('weasyprint'),'literal_equation_labels_preserved':True,'LaTeX_compiled':False}
 (P/'pdf_render_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
