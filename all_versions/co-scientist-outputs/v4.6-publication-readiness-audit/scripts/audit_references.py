from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests,re,json,csv,hashlib,unicodedata
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-20-v4.6';text=(BASE/'full_paper.md').read_text();split=text.index('## References');body=text[:split];bib=text[split:]
entries=[]
for m in re.finditer(r'^\*\*\[([RDW]\d+)\]\*\* (.+)$',text,re.M):
 label,entry=m.groups();doi=re.search(r'https://doi.org/(10\.[^\s]+)',entry);url=re.search(r'https?://[^\s]+',entry)
 entries.append(dict(label=label,entry=entry,doi=doi[1].rstrip('.,') if doi else '',url=url[0].rstrip('.,') if url else '',line=text[:m.start()].count('\n')+1))
# Parse bracketed citation lists/ranges without treating labels as equivalence proof.
citations=[]
for m in re.finditer(r'\[([^\]\n]+)\]',body):
 group=m[1]
 if not re.fullmatch(r'[RDW\d,\s\-–]+',group) or not re.search(r'[RDW]\d',group):continue
 expanded=[];prefix=None
 for part in group.split(','):
  part=part.strip();rg=re.fullmatch(r'([RDW])(\d+)\s*[-–]\s*([RDW])?(\d+)',part)
  if rg and (rg[3] is None or rg[3]==rg[1]):
   prefix=rg[1];expanded += [prefix+(f'{j:02d}' if prefix=='W' else str(j)) for j in range(int(rg[2]),int(rg[4])+1)]
  else:
   for cm in re.finditer(r'([RDW])(\d+)',part):
    prefix=cm[1];expanded.append(prefix+(f'{int(cm[2]):02d}' if prefix=='W' else str(int(cm[2]))))
 for label in expanded:citations.append(dict(label=label,line=body[:m.start()].count('\n')+1,group=group))
labels={e['label'] for e in entries};unknown=sorted({x['label'] for x in citations}-labels)
def fetch(doi):
 is_data=doi.startswith(('10.5281/','10.25919/','10.17182/'));api=('https://api.datacite.org/dois/' if is_data else 'https://api.crossref.org/works/')+doi
 try:
  r=requests.get(api,timeout=30,headers={'User-Agent':'Academia-Co-scientist bibliographic-metadata-audit/1.0'});r.raise_for_status();j=r.json()
  if is_data:
   a=j['data']['attributes'];out=dict(doi=doi,registry='DataCite',title='; '.join(t['title'] for t in a.get('titles',[])),authors=[c.get('name','') for c in a.get('creators',[])],year=a.get('publicationYear'),publisher=a.get('publisher'),version=a.get('version'),url=a.get('url'),dates=a.get('dates',[]),related_identifiers=a.get('relatedIdentifiers',[]),rights=a.get('rightsList',[]),state=a.get('state'),resource_type=a.get('types',{}))
  else:
   a=j['message'];out=dict(doi=doi,registry='Crossref',title='; '.join(a.get('title',[])),authors=[' '.join([c.get('given',''),c.get('family','')]).strip() for c in a.get('author',[])],year=a.get('published',{}).get('date-parts',[[None]])[0][0],publisher=a.get('publisher'),container_title=a.get('container-title',[]),volume=a.get('volume'),issue=a.get('issue'),pages=a.get('page'),published_online=a.get('published-online'),published_print=a.get('published-print'),url=a.get('URL'),resource_type=a.get('type'))
  return doi,dict(status='registry_metadata_retrieved',http_status=r.status_code,metadata_api=api,**out)
 except Exception as ex:return doi,dict(doi=doi,status='unresolved_this_attempt',metadata_api=api,error=str(ex))
unique=sorted({e['doi'] for e in entries if e['doi']});meta=dict(ThreadPoolExecutor(max_workers=8).map(fetch,unique))
(P/'reference_metadata.json').write_text(json.dumps(dict(audited_at=datetime.now(timezone.utc).isoformat(),scope='Bibliographic registry metadata only; no cited full-text correctness, priority or dataset-body access implied',records=list(meta.values())),indent=2,ensure_ascii=False)+'\n')
rows=[]
for e in entries:
 d=meta.get(e['doi'],{});a=d.get('authors',[]);duplicate=[x['label'] for x in entries if x['doi'] and x['doi']==e['doi'] and x['label']!=e['label']]
 rows.append(dict(label=e['label'],manuscript_line=e['line'],in_text_occurrences=sum(x['label']==e['label'] for x in citations),doi=e['doi'],exact_DOI_duplicate_labels='; '.join(duplicate),registry_status=d.get('status','non_DOI_record_requires_separate_check'),registry_title=d.get('title',''),registry_authors='; '.join(a),registry_year=d.get('year',''),registry_url=d.get('url',''),metadata_api=d.get('metadata_api',''),manuscript_entry=e['entry'],manual_review='PENDING: title, author order, dates and source-content support require review'))
with (P/'reference_audit.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(P/'citation_occurrences.csv').write_text('label,line,bracket_group\n'+''.join(f'{c["label"]},{c["line"]},"{c["group"]}"\n' for c in citations))
report=dict(manuscript_SHA256=hashlib.sha256(text.encode()).hexdigest(),bibliographic_labels=len(entries),citation_occurrences=len(citations),unique_DOIs=len(unique),DOI_labels=sum(bool(e['doi']) for e in entries),unknown_citation_labels=unknown,uncited_labels=[e['label'] for e in entries if not any(c['label']==e['label'] for c in citations)],retrieved=sum(m['status']=='registry_metadata_retrieved' for m in meta.values()),unresolved_DOIs=[k for k,v in meta.items() if v['status']!='registry_metadata_retrieved'],non_DOI_labels=[e['label'] for e in entries if not e['doi']],full_bibliographic_priority_audit_complete=False)
(P/'citation_structure_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
