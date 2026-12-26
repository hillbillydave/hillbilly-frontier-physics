"""Bounded all-page geometry/resource screening and full source-math inventory.
Does not rasterize pages or extract PDF prose; visual review is recorded separately.
"""
from pathlib import Path
import pdfplumber,json,csv,hashlib,subprocess,re,collections
from pypdf import PdfReader
P=Path(__file__).resolve().parent.parent;A=P/'audit';A.mkdir(exist_ok=True);B=P.parent/'full-program-paper-2026-11-20-v4.8'
visual={1:'Title/date and abstract; dense scope contract.',88:'Empirical declarations distinguished from COI in correction.',89:'Obligation arrows and unproved composition labels inspected.',90:'Funding/COI and potential benefits visible.',91:'Licensing/scope declarations legible.',124:'Mixed plain-text subscripts in E.7; displayed equations legible.',128:'Development-results table inspected; scientific values not newly reanalysed.',130:'G.2 inline kappa_f/kappa_E/Delta_r are literal text; numbered labels separate from equations.',136:'Appendix I explicit documentary/eligibility limits.',137:'Reservation table visible; no confirmatory result claimed.',138:'Pending investigator status inspected.',141:'Stale version 4.7 confirmed; table and archive distinction inspected.',159:'O.1 plain-text exponential/trace formulas contrasted with display math.',162:'Gibbs differentiation/chain-rule displays inspected; mixed inline styles.',163:'O.4 literal e^(...) expressions confirmed; O.5 display legible.',169:'Reference/licensing notice inspected.',171:'Original license title/first page inspected.',193:'Original license final page has repeated header only; preserved unchanged.'}
visual.update({14:'T1 quantifiers and source-detectability displays inspected.',20:'Residual/Pinsker bound displays inspected; not a full proof audit.',43:'Confirmed literal f_ret/tau_ret/r_KM exponent formatting.',51:'Reference-sensitivity bound displays inspected.',57:'Overdamped reduction displays inspected.',61:'Square-glyph flag is the intended d’Alembertian; not a missing-glyph finding.',75:'Execution/held-out gates remain explicitly open.',97:'Thermal susceptibility displays inspected.',106:'Memory/noise counterexample displays inspected.',112:'Conditional weak-field/Yukawa displays inspected.'})
final_visual={1:'Final title explicitly states UTC and v4.8.1.',61:'Square glyph confirmed as intended d’Alembertian.',88:'Empirical declarations distinguished from funding/COI.',90:'Confirmed author declarations preserved.',91:'Current licensing and software statements inspected.',129:'Equation (16) moved with its label; equation (15) legible.',130:'Equation (16) and label now together; short table not stranded.',131:'Four-row terminal-diagnostic table kept together; G.3 notation remains mixed.',138:'Reservation table continuation and access/eligibility history inspected.',139:'Pending investigator action clearly distinguished from author declarations.',140:'Historical archive and current candidate distinction begins here.',141:'Corrected current-version statement and archive relation inspected.',142:'Conditional/open status summary table inspected.',163:'O.4 literal exponent notation remains an open issue.',169:'Current licensing reference inspected; legal review still pending.',193:'Original header-only license final page preserved.'}
allrows=[];summaries=[]
for edition,folder in [('4.8',B),('4.8.1',P)]:
 file=folder/'full_paper.pdf';reader=PdfReader(file);pageids={page.indirect_reference.idnum for page in reader.pages};named=reader.named_destinations;fonts={};broken=[];ann_count=0
 for n,page in enumerate(reader.pages,1):
  resources=page.get('/Resources',{}).get_object();resourcefonts=resources.get('/Font',{}).get_object()
  for name,ref in resourcefonts.items():
   font=ref.get_object();desc=font.get('/FontDescriptor');descendants=font.get('/DescendantFonts');actual=descendants[0].get_object() if descendants else font;descriptor=actual.get('/FontDescriptor');descriptor=descriptor.get_object() if descriptor else {}
   embedded=any(key in descriptor for key in ['/FontFile','/FontFile2','/FontFile3']) or font.get('/Subtype')=='/Type3'
   key=str(font.get('/BaseFont',name));fonts[key]={'subtype':str(font.get('/Subtype')),'embedded':embedded,'ToUnicode_present':'/ToUnicode' in font}
  for ref in page.get('/Annots',[]):
   annotation=ref.get_object();action=annotation.get('/A',{});action=action.get_object() if hasattr(action,'get_object') else action
   destination=annotation.get('/Dest') or (action.get('/D') if action.get('/S')=='/GoTo' else None)
   if destination is None:continue
   ann_count+=1;valid=False
   if isinstance(destination,(list,tuple)) and destination:
    target=destination[0];valid=getattr(target,'idnum',None) in pageids or isinstance(target,int) and 0<=target<len(reader.pages)
   elif isinstance(destination,str):valid=destination in named
   if not valid:broken.append({'page':n,'destination':str(destination)[:180]})
 with pdfplumber.open(file) as pdf:
  for number,page in enumerate(pdf.pages,1):
   chars=page.chars;objects=chars+page.rects+page.curves+page.lines+page.images
   outside=[x for x in objects if x.get('x0',0)<-.5 or x.get('x1',0)>page.width+.5 or x.get('top',0)<-.5 or x.get('bottom',0)>page.height+.5]
   suspect=sum(c.get('text') in ['\ufffd','\u25a1','\u25a0'] or '(cid:' in c.get('text','') for c in chars)
   rows=dict(edition=edition,PDF_page=number,width_pt=round(page.width,2),height_pt=round(page.height,2),text_glyph_count=len(chars),vector_curve_count=len(page.curves),image_count=len(page.images),objects_outside_MediaBox=len(outside),replacement_or_square_glyph_candidates=suspect,sparse_text_candidate=len(chars)<200,mechanical_geometry_screen='complete',visual_review='reviewed' if number in (visual if edition=='4.8' else final_visual) else 'pending',visual_notes=(visual if edition=='4.8' else final_visual).get(number,''),math_proof_review='not_certified')
   allrows.append(rows)
  del pdf
 summary=dict(edition=edition,PDF_SHA256=hashlib.sha256(file.read_bytes()).hexdigest(),pages=len(reader.pages),all_page_geometry_screen_complete=True,fonts=fonts,font_embedding_metadata_all_true=all(v['embedded'] for v in fonts.values()),internal_destination_annotations=ann_count,unresolved_internal_destinations=broken,pages_outside_MediaBox=[r['PDF_page'] for r in allrows if r['edition']==edition and r['objects_outside_MediaBox']],replacement_glyph_candidate_pages=[r['PDF_page'] for r in allrows if r['edition']==edition and r['replacement_or_square_glyph_candidates']],sparse_text_pages=[r['PDF_page'] for r in allrows if r['edition']==edition and r['sparse_text_candidate']])
 summaries.append(summary)
with (A/'page_audit_ledger.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
(A/'all_page_mechanical_checks.json').write_text(json.dumps(summaries,indent=2)+'\n')
s=(P/'full_paper.md').read_text();ast=json.loads(subprocess.run(['pandoc',str(P/'full_paper.md'),'--from=markdown+tex_math_dollars-fancy_lists','--to=json'],capture_output=True,text=True,check=True).stdout)
maths=[];images=[];codes=[]
def walk(node):
 if isinstance(node,dict):
  if node.get('t')=='Math':maths.append(dict(kind=node['c'][0]['t'],tex=node['c'][1]))
  if node.get('t')=='Image':images.append(node)
  if node.get('t')=='Code':codes.append(node['c'][1])
  for x in node.values():walk(x)
 elif isinstance(node,list):
  for x in node:walk(x)
walk(ast)
for i,item in enumerate(maths,1):item['math_AST_index']=i
with (A/'math_inventory.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=['math_AST_index','kind','tex']);w.writeheader();w.writerows(maths)
# Source locations: all display formulas and residual raw-notation candidates.
section='';candidates=[];display=False;code=False
for line_num,line in enumerate(s.splitlines(),1):
 if line.startswith('#'):section=line.lstrip('#').strip()
 if line.strip().startswith('```'):code=not code
 if line.strip()=='$$':display=not display;continue
 if code or display or line.startswith('#'):continue
 # Remove real inline math and code before testing. These are candidates, not automatic errors.
 prose=re.sub(r'`[^`]*`','',re.sub(r'\$[^$\n]+\$','',line))
 tokens=re.findall(r'(?<![\w/])(?:[A-Za-zΑ-ω]+_[A-Za-z0-9]+|[A-Za-zΑ-ω]+\^\([^)]*\)|Tr\([^)]*\)|exp\([^)]*\))',prose)
 if tokens:candidates.append(dict(source_line=line_num,section=section,candidates=' | '.join(tokens),source_excerpt=line[:650],status='manual_review_required'))
with (A/'notation_candidates.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=['source_line','section','candidates','source_excerpt','status']);w.writeheader();w.writerows(candidates)
labels=[int(x) for x in re.findall(r'^\((\d+)\)\s*$',s,re.M)];defs=set(re.findall(r'^\*\*\[([RWD]\d+)\]\*\*',s,re.M));uses=set(re.findall(r'\[((?:[RWD]\d+)(?:\s*,\s*[RWD]\d+)*)\]',s));used={x.strip() for group in uses for x in group.split(',')}
record=dict(display_formulas=sum(x['kind']=='DisplayMath' for x in maths),inline_math_objects=sum(x['kind']=='InlineMath' for x in maths),numbered_equation_labels=labels,numbered_labels_unique=len(labels)==len(set(labels)),labels_one_to_32=labels==list(range(1,33)),standalone_image_nodes=len(images),arrow_diagram_display_candidates=sum(('\\longrightarrow' in x['tex'] or '\\rightarrow' in x['tex']) and x['kind']=='DisplayMath' for x in maths),raw_notation_candidate_paragraphs=len(candidates),undefined_bibliography_labels=sorted(used-defs),raw_notation_candidates_are_not_automatically_errors=True,all_math_proofs_checked=False)
(A/'source_notation_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2));print(json.dumps([{k:v for k,v in d.items() if k!='fonts'} for d in summaries],indent=2))
