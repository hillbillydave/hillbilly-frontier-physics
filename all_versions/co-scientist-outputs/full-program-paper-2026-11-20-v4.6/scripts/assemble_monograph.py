"""Integrate the approved precision corrections into immutable v4.5."""
from pathlib import Path
import re,json,csv,hashlib,difflib,subprocess
from collections import Counter
from formal_sections import audit,FIELDS
P=Path(__file__).resolve().parent.parent;BASE=P.parent/'full-program-paper-2026-11-20-v4.5/full_paper.md';old=BASE.read_text();text=old
expected='3877df40df32446955b9e122c380c06e08fbe0ed36fc5b5a4ba83ebaa3061681';assert hashlib.sha256(old.encode()).hexdigest()==expected
subprocess.run(['python3',str(P/'scripts/verify_precision_closures.py')],check=True,stdout=subprocess.DEVNULL)
newchecks=json.loads((P/'precision_closure_checks.json').read_text())
def once(a,b):
 global text
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,b,1)
def contract(status):
 vals=['The local hypotheses, regularity, comparison domains, norms and input conventions explicitly stated below.','The named mathematical, metric, dynamical or statistical quantities in this subsection.','Only the locally proved identity or bound is asserted; candidate structures, physical applicability and empirical readiness retain their separate statuses.','The derivation or explicit remaining obligation below; finite numerical checks supplement rather than replace proof.','Meet the declared bound or construction requirements without changing the active empirical endpoint or inventing missing inputs.','A within-hypothesis counterexample defeats the claim; missing model inputs, omitted responses or uncalibrated thresholds prevent its application.',status]
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,vals))+'\n\n'
def append(prefix,body):
 global text
 hs=list(re.finditer(r'^(#{1,4}) ([^\n]+)\n',text,re.M));hit=[i for i,m in enumerate(hs) if m[2].startswith(prefix)];assert len(hit)==1,(prefix,hit)
 i=hit[0];end=hs[i+1].start() if i+1<len(hs) else len(text);text=text[:end]+body.strip()+'\n\n'+text[end:]
once('Version 4.5 · 20 November 2026','Version 4.6 · 20 November 2026')
for a,b in [('No new full ZIP is produced for v4.5.','No new full ZIP is produced for v4.6.'),('including the present v4.5 edition','including the present v4.6 edition'),('this version 4.5 monograph','this version 4.6 monograph')]:
 if a in text:once(a,b)
once('Physical alignment, informational gravity, propulsion and observational confirmation are not established.','A compact-domain local reference-sensitivity proof, a conditional overdamped comparison theorem, a conservation-aware conjectural metric stress and population-null sampling clarification further separate proved components from open physical programs. Physical alignment, informational gravity, propulsion and observational confirmation are not established.')
source=(P/'sections/precision_closures.md').read_text();parts=re.split(r'<!-- SECTION:([a-z0-9_]+) -->\n',source);assert not parts[0].strip();blocks=dict(zip(parts[1::2],parts[2::2]));assert len(blocks)==6
for key,anchor in [('status','1.2.'),('l4','12.14.'),('action','13.1.'),('overdamped','14.2.'),('metric','15.2.'),('null','23. T8C')]:
 body=re.sub(r'\[\[CONTRACT:([^\]]+)\]\]',lambda m:contract(m[1]).strip(),blocks[key]);assert '[[' not in body;append(anchor,body)
# Normalize the active status cells, not every historical use of ordinary English.
once('| T1 Matter–State Excitation | Established under assumptions |','| T1 Matter–State Excitation | PROVEN under assumptions |')
once('| T2 Controlled Reduction | Established under assumptions |','| T2 Controlled Reduction | PROVEN under assumptions |')
once('| T3 Observable Reduction | Established in its mathematical domain |','| T3 Observable Reduction | PROVEN in its mathematical domain |')
once('The word “established” refers to the proposition under its stated hypotheses. It does not mean experimentally established matter–information coupling, a complete theory of gravity or an observed device effect. A program remains open even when some component identities or software checks are proved.','Under §1.2.1, PROVEN labels a mathematical result in its stated domain; upper-case ESTABLISHED labels only a specified reproduced computational claim. Neither means experimentally verified matter–information coupling, completed gravity or an observed device effect. The ordinary word “established” in historical prose retains its local context. Parent programs remain open when only component identities or software checks are available.')
append('25.1.','**v4.6 precision update.** T4F-L4 (§12.15) is a PROVEN local sensitivity inequality, not a demonstration of useful robustness for a physical reference class. T5-OD (§14.3) is a CONDITIONAL theorem from supplied damping and controlled data, not completed action/bath emergence. T6A-METRIC (§15.3) is CONJECTURAL; its divergence identity is proved but conservation and joint physical closure are not automatic. The population-null and sampling laws in §23.1 do not register or execute T8. The existing T3/T4C/T4D domain restrictions and physical T4F/T5/T6/T7 frontiers remain unchanged.')
with (BASE.parent/'frontier_register.csv').open(newline='') as f:oldrows=list(csv.DictReader(f))
rows=[dict(r) for r in oldrows];fields=list(rows[0])
def add(i,label,cat,loc,dep,ev,lim):rows.append(dict(zip(fields,[i,label,cat,loc,dep,ev,lim])))
add('T4F-L4','Local reference sensitivity bound','Proven Theorem','12.15','Fixed M/gauge/covariance; consistent Gibbs map; compact convex nondegenerate C1 chart','Segment integral and bounded derivative; R_K <= L_K diam(K_adm)','Does not establish R_K < physical tolerance, class justification, universality or observable prediction')
add('T5-OD','Conditional overdamped reduction from a supplied dissipative equation','Conditional Theorem','13.2; 14.3','Positive m/gamma/k; smooth source; equal initial positions; controlled initial velocity; 4a tau<1','Explicit Green-function position and derivative bounds with initial layer','Damping is input; no general bath/noise elimination, informational action emergence or uniform arbitrary-data derivative approximation')
add('T6A-METRIC','Conjectural scalar-derived candidate metric closure','Tracked Assumption','15.3','Local informational scalar assignment, physical normalization, full composite variation and compatible dynamics','Derive or explicitly posit the coupled fields; prove total-stress and metric consistency','CONJECTURAL; not the conditional T6A-L1 finite ODE theorem; inserted Einstein tensor and Newton constant remain inputs')
add('T6A-METRIC-DIV','Constant-A scalar stress divergence identity','Proven Theorem','15.3','Smooth Lorentzian metric and C2 real scalar; constant A; differentiable V','Metric compatibility and symmetric scalar Hessian','Covariance/identity do not imply conservation or provide the composite informational field equation')
add('T8-NULL-GAUSS','Gaussian variance-ratio sampling law and population-null distinction','Proven Theorem','23.1','Independent iid Gaussian blocks; declared estimator divisors and sample sizes; positive variance','Independent chi-square decomposition and normalized ratio law','Marginal benchmark law only; not actual timing-pipeline calibration, new endpoint, registration or empirical validation')
assert rows[:len(oldrows)]==oldrows and len(rows)==104 and len({r['id'] for r in rows})==104
with (P/'frontier_register.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
coverage=audit(text);assert coverage['all_sections_have_seven_fields'],coverage
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',text,re.S);it=iter(newmath);assert all(any(c==m for c in it) for m in oldmath)
assert all(c in text for c in re.findall(r'^\*\*Assumptions\.\*\*[^\n]+',old,re.M))
refs=lambda s:re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M);assert refs(old)==refs(text)
def numbered(s):
 out={}
 for m in re.finditer(r'^\((\d+)\)$',s,re.M):out[m[1]]=list(re.finditer(r'\$\$(.*?)\$\$',s[:m.start()],re.S))[-1][1]
 return out
assert numbered(text)==numbered(old) and len(numbered(text))==32
start='## 22. T8B';end='## 23. T8C';assert old[old.index(start):old.index(end)]==text[text.index(start):text.index(end)]
start='## Appendix O.';end='## References';assert old[old.index(start):old.index(end)]==text[text.index(start):text.index(end)]
assert (P/'pulsar_preregistration_template.md').read_bytes()==(BASE.parent/'pulsar_preregistration_template.md').read_bytes()
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
assert len(re.findall(r'^## Appendix [A-Z]\.',text,re.M))==15
(P/'full_paper.md').write_text(text);(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
record=dict(revision='4.6',base_manuscript_sha256=expected,revised_manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),parts=7,main_chapters=25,appendices=15,frontier_register_rows=len(rows),frontier_categories=dict(Counter(r['primary_classification'] for r in rows)),all_99_prior_registry_rows_unchanged=True,section_contract_count=coverage['sections_checked'],all_sections_have_seven_fields=True,prior_display_count=len(oldmath),new_display_count=len(newmath),all_prior_display_equations_preserved_in_order=True,all_prior_scope_contracts_preserved=True,reference_entries_unchanged=True,all_32_legacy_numbered_equations_unchanged=True,entire_active_protocol_chapter_unchanged=True,entire_reference_coupling_appendix_unchanged=True,preregistration_template_bit_identical=True,new_synthetic_component_checks_passed=newchecks['checks_passed'],physical_T4F_T5_T6_T7_completed=False,protocol_registered=False,cohort_accessed=False,empirical_test_performed=False,full_research_code_zip_created=False,LaTeX_compiled=False)
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');(P/'revision_v4.6.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.5/full_paper.md',tofile='v4.6/full_paper.md')))
assert hashlib.sha256(BASE.read_bytes()).hexdigest()==expected
print(json.dumps(record,indent=2))
