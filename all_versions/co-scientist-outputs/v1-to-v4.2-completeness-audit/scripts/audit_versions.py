"""Compare located unified-manuscript snapshots only; never inspect measurement inputs."""
from pathlib import Path
import re,json,hashlib,unicodedata,zipfile
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
ROOT=Path('co-scientist-outputs');OUT=ROOT/'v1-to-v4.2-completeness-audit'
paths=[ROOT/'research-program-paper-2026-11-17/research_program_paper.md',*sorted(ROOT.glob('full-program-paper-*/full_paper.md'))]
TARGET=ROOT/'full-program-paper-2026-11-19-v4.2/full_paper.md'
def norm(s):return re.sub(r'\s+',' ',s).strip()
def parse(p,override=None,content=None,origin=None):
 text=p.read_text() if content is None else content
 version=override or re.search(r'Version\s+(\d+(?:\.\d+)?)',text[:3000],re.I)[1]
 source_path=origin or str(p)
 lines=text.splitlines();blocks=[];heading='Front matter';i=0
 while i<len(lines):
  if not lines[i].strip():i+=1;continue
  start=i
  if re.match(r'^#{1,6} ',lines[i]):
   heading=lines[i].lstrip('# ').strip();kind='heading';i+=1
  elif lines[i].strip() in ['$$',r'\[']:
   ending='$$' if lines[i].strip()=='$$' else r'\]'
   i+=1
   while i<len(lines) and lines[i].strip()!=ending:i+=1
   i+=1;kind='display_math'
  else:
   while i<len(lines) and lines[i].strip() and not re.match(r'^#{1,6} ',lines[i]) and lines[i].strip() not in ['$$',r'\[']:i+=1
   if i==start:i+=1
   b='\n'.join(lines[start:i])
   kind='scope_contract' if b.startswith('**Assumptions.**') else ('table' if b.startswith('|') else 'prose')
   if re.fullmatch(r'\(\d+\)',b.strip()):kind='equation_label'
   elif len(re.findall(r'\w+',b))<5:kind='short_structural' if kind=='prose' else kind
  body='\n'.join(lines[start:i]);blocks.append(dict(version=version,path=source_path,heading=heading,line=start+1,end_line=i,kind=kind,text=body,key=norm(body)))
 return dict(version=version,path=source_path,sha256=hashlib.sha256(text.encode()).hexdigest(),bytes=len(text.encode()),lines=len(lines),whitespace_items=len(text.split()),heading_count=sum(b['kind']=='heading' for b in blocks),display_count=sum(b['kind']=='display_math' for b in blocks),blocks=blocks)
versions=[parse(p) for p in paths]
archive=ROOT/'unified-research-audit/unified_repair_bundle.zip';member='unified_repair/unified_manuscript.md'
with zipfile.ZipFile(archive) as z: prec=z.read(member).decode()
versions.append(parse(archive,override='antecedent-1.0',content=prec,origin=str(archive)+'!'+member))
versions.append(parse(ROOT/'unified-research-audit/unified_manuscript.md',override='antecedent-1.1'))
target=next(v for v in versions if v['path']==str(TARGET));historical=[v for v in versions if v!=target]
targetnorm=norm(TARGET.read_text());tblocks=target['blocks'];lookup={}
for b in tblocks:lookup.setdefault(b['key'],[]).append(b)
units={}
for v in historical:
 for b in v['blocks']:
  key=b['key']
  if key not in units:units[key]=dict(id='U'+str(len(units)+1).zfill(4),kind=b['kind'],text=b['text'],occurrences=[])
  units[key]['occurrences'].append({k:b[k] for k in ['version','path','heading','line','end_line']})
unique=list(units.values());vec=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=1,sublinear_tf=True)
mat=vec.fit_transform([b['text'] for b in tblocks]+[u['text'] for u in unique]);sims=(mat[len(tblocks):]@mat[:len(tblocks)].T).toarray()
for index,u in enumerate(unique):
 key=norm(u['text']);exact=lookup.get(key,[])
 if exact:
  u['automatic']='exact_whitespace_normalized';u['target']={k:exact[0][k] for k in ['heading','line','end_line']}
 elif key in targetnorm and len(key)>20:
  u['automatic']='contained_whitespace_normalized';u['target']=None
 else:u['automatic']='requires_review';u['target']=None
 top=np.argsort(sims[index])[-4:][::-1]
 u['candidates']=[dict(score=float(sims[index,j]),heading=tblocks[j]['heading'],line=tblocks[j]['line'],kind=tblocks[j]['kind'],text=tblocks[j]['text']) for j in top]
analysis=dict(target={k:v for k,v in target.items() if k!='blocks'},versions=[{k:v for k,v in v.items() if k!='blocks'} for v in versions],unique_units=unique)
Path('/tmp/hf-lineage-analysis.json').write_text(json.dumps(analysis,indent=2))
review=[u for u in unique if u['automatic']=='requires_review']
Path('/tmp/hf-review-queue.md').write_text('\n\n'.join('## '+u['id']+' | '+u['kind']+' | '+','.join(dict.fromkeys(o['version'] for o in u['occurrences']))+'\n'+u['occurrences'][0]['heading']+'\n\n'+u['text']+'\n\nBEST '+str(round(u['candidates'][0]['score'],3))+' '+u['candidates'][0]['heading']+' L'+str(u['candidates'][0]['line'])+'\n'+u['candidates'][0]['text'] for u in review))
print(json.dumps(dict(versions=len(versions),historical_occurrences=sum(len(v['blocks']) for v in historical),unique_historical_units=len(unique),requires_review=len(review),review_by_kind={k:sum(u['kind']==k for u in review) for k in sorted(set(u['kind'] for u in review))}),indent=2))
