"""Final presentation pass and invariant refresh; does not overwrite builders."""
from pathlib import Path
import re,json,hashlib,difflib
from formal_sections import audit
P=Path(__file__).resolve().parent.parent
B=P.parent/'full-program-paper-2026-11-20-v4.6'
p=P/'full_paper.md';s=p.read_text();old=(B/'full_paper.md').read_text()
# References is a named (unnumbered) parent contract, omitted by first-pass compaction.
a=s.index('## References');head=s[:a];tail=s[a:]
fields=['Assumptions','Definitions','Theorem Statement','Proof or Proof Obligation','Success Criteria','Failure Criteria','Current Status']
contract=re.search(r'^\*\*Assumptions\.\*\*.*$',tail,re.M)[0]
parts=re.split(r'(?=^### )',tail,flags=re.M)
short=' '.join('**'+f+'.** Inherited from the References scope contract.' for f in fields)
for i in range(1,len(parts)):
 if contract in parts[i]:parts[i]=parts[i].replace(contract,short,1)
s=head+''.join(parts)
p.write_text(s)
# Record actual invariants, not inferred success.
hashbytes=lambda x:hashlib.sha256(x).hexdigest()
assert hashbytes((B/'full_paper.md').read_bytes())=='66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2'
assert s[s.index('## 22. T8B'):s.index('## 23. T8C')]==old[old.index('## 22. T8B'):old.index('## 23. T8C')]
for f in ['frontier_register.csv','pulsar_preregistration_template.md']:assert (P/f).read_bytes()==(B/f).read_bytes()
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',s,re.S)
assert len(oldmath)==len(newmath)==373
assert [i for i,(x,y) in enumerate(zip(oldmath,newmath)) if x!=y]==[133]
assert re.findall(r'^\((\d+)\)\s*$',s,re.M)==re.findall(r'^\((\d+)\)\s*$',old,re.M)==list(map(str,range(1,33)))
coverage=audit(s);assert coverage['all_sections_have_seven_fields']
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
r=json.loads((P/'revision_checks.json').read_text());r['manuscript_SHA256']=hashbytes(p.read_bytes());r['compacted_contracts']=186;r['postpass']='Appendix O contraction notation, kernel-fixture notation, and three named References inheritances.'
(P/'revision_checks.json').write_text(json.dumps(r,indent=2)+'\n')
(P/'revision_v4.7.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='v4.6/full_paper.md',tofile='v4.7/full_paper.md')))
print(json.dumps(r,indent=2))
