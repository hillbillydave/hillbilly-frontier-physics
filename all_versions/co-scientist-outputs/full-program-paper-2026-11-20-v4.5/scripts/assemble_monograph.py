"""Integrate corrected reference/coupling lemmas into immutable v4.4."""
from pathlib import Path
import re,json,csv,hashlib,difflib,subprocess
from formal_sections import audit,FIELDS
P=Path(__file__).resolve().parent.parent;BASE=P.parent/'full-program-paper-2026-11-20-v4.4/full_paper.md';old=BASE.read_text();text=old
expected='a73395dc6e1306f70475bddece5de494d033d3444d2c498d93e5920bfd292a31';assert hashlib.sha256(old.encode()).hexdigest()==expected
subprocess.run(['python3',str(P/'scripts/verify_reference_coupling.py')],check=True,stdout=subprocess.DEVNULL)
newchecks=json.loads((P/'reference_coupling_checks.json').read_text())
def once(a,b):
 global text
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,b,1)
def contract(status):
 vals=['The explicit finite-dimensional, strict-feasibility, invariant-domain, regularity and nondegeneracy hypotheses below and in Appendix O.','Policy-selected modular references, coupled fixed points, parameter sensitivity and finite-state evolution.','Only the stated conditional mathematical component is established; physical reference and metric construction remain open.','The analytical derivations and counterexamples in Appendix O; finite fixtures supplement the proofs.','Verify all local hypotheses and preserve the physical/empirical completion gates.','A within-hypothesis counterexample refutes a component; missing physical inputs or violated domains prevent its application.',status]
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,vals))+'\n\n'
def append(prefix,body):
 global text
 hs=list(re.finditer(r'^(#{1,4}) ([^\n]+)\n',text,re.M));hit=[i for i,m in enumerate(hs) if m[2].startswith(prefix)];assert len(hit)==1,(prefix,hit)
 i=hit[0];end=hs[i+1].start() if i+1<len(hs) else len(text);text=text[:end]+body.strip()+'\n\n'+text[end:]
once('Version 4.4 · 20 November 2026','Version 4.5 · 20 November 2026')
for a,b in [('No new full ZIP is produced for v4.4.','No new full ZIP is produced for v4.5.'),('including the present v4.4 edition','including the present v4.5 edition'),('this version 4.4 monograph','this version 4.5 monograph')]:
 if a in text:once(a,b)
once('Physical alignment, informational gravity, propulsion and observational confirmation are not established.','Corrected maximum-entropy reference, coupled fixed-point and sensitivity statements are supplied with counterexamples to insufficient hypotheses. A conditional finite-dimensional state/reference/geometric-coordinate evolution is separated from the still-open physical metric theory. Physical alignment, informational gravity, propulsion and observational confirmation are not established.')
app=(P/'sections/reference_coupling.md').read_text();app=re.sub(r'\[\[CONTRACT:([^\]]+)\]\]',lambda m:contract(m[1]).strip(),app);assert '[[' not in app
once('## References',app+'\n## References')
append('12.13.','### 12.14. T4F-L1–L3 — Reference construction, fixed points and sensitivity\n\n'+contract('T4F-L1 proved for a specified strictly feasible constraint policy; corrected L2–L3 conditional; physical T4F open.')+'''Appendix O.1 proves that a fixed finite observable/constraint policy with a strictly positive feasible state has a unique full-rank maximum-entropy reference. The positive feasible set itself is not closed; the proof uses its compact semidefinite closure and proves the maximizer is interior. A unique K requires an identity convention. Constraint and coarse-graining selection remain inputs, so arbitrary physical reference choice has not been removed.

Appendix O.2 corrects the proposed fixed-point theorem: for a one-step reference update one needs Lipschitz control of U in K, not only in rho, and an invariant complete domain. A three-fixed-point counterexample satisfies the original wrong-argument product condition. A one-step reference fixed point is not automatically a joint state/reference equilibrium; a separate small-gain bound a+bc<1 establishes the latter for the specified coupled iteration.

Appendix O.3 proves finite parameter sensitivity under a uniform contraction/parameter bound, or a local differentiable branch with the full composite derivatives. Alignment requires consistent Gibbs pairs and positive variance floors; the entropy-contamination consequence additionally needs nonzero alignment and retains only the weak-static limiting interpretation. A failed norm-contraction test does not itself prove instability. These are scoped mathematical results, not a physical derivation of the reference-selection policy.
''')
append('15.1.','### 15.2. T6A-L1 and the joint-coupling obligation ledger\n\n'+contract('Conditional local finite-dimensional ODE existence and trajectory positivity; T6A-L2–L7 physical obligations remain open.')+'''Appendix O.4 shows that Gibbs differentiation is an exact tangent identity and that naive relaxation toward a moving reference does not preserve K=F(T,rho,g). Exact compatibility instead requires the differentiated constraint or a justified algebraic elimination; a constant target is not a constant actual reference unless appropriately initialized.

Appendix O.5 proves local existence for a fully specified locally Lipschitz finite-dimensional ansatz and supplies an explicit reset positivity/full-rank proof. A state-dependent feedback law need not define a linear CPTP map on initial states. No continuum metric PDE, gravitational constraint, physical matter closure or energy conservation is inferred from naming arbitrary coefficient maps. Appendix O.6 retains the separate T6A-L2–L7 ledger, instantaneous entropy geometry and moving-reference scalar terms. Thus neither the full T6A statement nor the claim that T1–T4 already derive the physical matter/reference/source chain is established.
''')
append('FC1.','**Scoped mathematical progress in v4.5.** T4F-L1 in Appendix O.1 selects a unique entropy-maximizing state only after a strictly feasible constraint policy is specified. Corrected L2–L3 provide conditional fixed-point and sensitivity results, not a derivation of that policy or its physical contraction constants. Physical T4F, H-K and HA4 retain their open/tracked statuses.')
append('FC8.','**Finite ansatz versus the joint physical theorem.** Appendix O.5 proves only a supplied finite ODE result. The relaxation reference law generally violates the exact instantaneous selection constraint, and a continuum metric system needs its own function spaces, gauge and constraint estimates. T6A-L2–L7 remain separate obligations as listed in Appendix O.6.')
append('25.1.','**Reference-lemma status update.** The maximum-entropy construction T4F-L1 is proved for its chosen strictly feasible finite constraint policy. Corrected T4F-L2–L3 and T6A-L1 are conditional mathematical components (Appendix O). The physical parent T4F/T6 programs in the table remain open; these lemmas do not establish nature\'s reference principle, full metric evolution or a universal alignment certificate.')
# Extend the frozen category registry without overwriting the old primary statuses.
with (BASE.parent/'frontier_register.csv').open(newline='') as f:rows=list(csv.DictReader(f))
fields=list(rows[0])
def add(i,label,cat,loc,dep,ev,lim):rows.append(dict(zip(fields,[i,label,cat,loc,dep,ev,lim])))
add('T4F-L1','Maximum-entropy reference existence under a fixed constraint policy','Proven Theorem','O.1; 12.14','Finite Hermitian constraints; strict feasibility; gauge','Compact-closure/interiority/strict-concavity proof','Does not derive observable/constraint policy or physical reference principle; no automatic continuity')
add('T4F-L2','Corrected reference/joint fixed-point statements','Conditional Theorem','O.2; 12.14','Invariant complete domain; correct argument Lipschitz bounds','q=cb<1 for frozen-input reference map, or a+bc<1 for coupled state feedback','Original wrong-argument product is insufficient; one-step fixed point is not a joint equilibrium')
add('T4F-L3','Fixed-point parameter stability and nondegenerate alignment consequence','Conditional Theorem','O.3; 12.14','Uniform contraction plus parameter bounds, or joint C1 composite; variance floors','Full composite derivative/sensitivity bound and positive alignment floor where eta used','No unrestricted any-M bound or finite-source entropy identity; failed sufficient test is not instability')
add('T6A-L1','Local existence for specified finite state/reference/geometric-coordinate ODE','Conditional Theorem','O.5; 15.2','Joint local Lipschitz maps, actual closure inputs and chart','Local ODE theorem plus reset trajectory-positivity formula','Not continuum metric PDE, exact reference-selection preservation or physical gravity derivation')
for i,label in [(2,'Physical admissibility and correct channel/conditional interpretation'),(3,'Exact physical reference compatibility'),(4,'Metric/internal-space reference response'),(5,'Moving-reference dynamical closure and reduction control'),(6,'Full symmetry/conservation and exchange structure'),(7,'Physical/geometric constraint propagation and stability')]:add('T6A-L'+str(i),label,'Open Theorem Program','O.6; 15.2','Specified coupled physical model and local hypotheses','Discharge the individual obligation in O.6','Proved finite/kinematic components do not complete the parent physical claim')
add('T6A-L2-COMP','Reset feedback trajectory positivity and full-rank bound','Proven Theorem','O.5','Specified Hermitian Hamiltonian, nonnegative integrable rate, Gibbs target','Variation-of-constants positive mixture and eigenvalue bound','Does not assert a linear CPTP map for nonlinear state feedback')
add('T6A-L5-COMP','Instantaneous moving-reference Gibbs entropy projection','Proven Theorem','O.6','Full-rank Gibbs reference; nonconstant K; interior matched projection','Apply the exact projection proof at each time','Does not preserve fixed-family invariance or close the moving scalar dynamics')
assert len(rows)==99 and len({r['id'] for r in rows})==len(rows)
with (P/'frontier_register.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
coverage=audit(text);assert coverage['all_sections_have_seven_fields'],coverage
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',text,re.S);it=iter(newmath)
assert all(any(c==m for c in it) for m in oldmath)
assert all(c in text for c in re.findall(r'^\*\*Assumptions\.\*\*[^\n]+',old,re.M))
refs=lambda s:re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M);assert refs(old)==refs(text)
def numbered(s):
 out={}
 for m in re.finditer(r'^\((\d+)\)$',s,re.M):out[m[1]]=list(re.finditer(r'\$\$(.*?)\$\$',s[:m.start()],re.S))[-1][1]
 return out
assert numbered(text)==numbered(old) and len(numbered(text))==32
start='## 22. T8B';end='## 23. T8C';assert old[old.index(start):old.index(end)]==text[text.index(start):text.index(end)]
assert (P/'pulsar_preregistration_template.md').read_bytes()==(BASE.parent/'pulsar_preregistration_template.md').read_bytes()
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
(P/'full_paper.md').write_text(text);(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
record=dict(revision='4.5',base_manuscript_sha256=expected,revised_manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),parts=7,main_chapters=25,appendices=15,frontier_register_rows=len(rows),section_contract_count=coverage['sections_checked'],all_sections_have_seven_fields=True,prior_display_count=len(oldmath),new_display_count=len(newmath),all_prior_display_equations_preserved_in_order=True,all_prior_scope_contracts_preserved=True,reference_entries_unchanged=True,all_32_legacy_numbered_equations_unchanged=True,entire_active_protocol_chapter_unchanged=True,preregistration_template_bit_identical=True,new_synthetic_component_checks_passed=newchecks['checks_passed'],physical_T4F_T6_T7_completed=False,protocol_registered=False,cohort_accessed=False,empirical_test_performed=False,full_research_code_zip_created=False,LaTeX_compiled=False)
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n');(P/'revision_v4.5.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.4/full_paper.md',tofile='v4.5/full_paper.md')))
assert hashlib.sha256(BASE.read_bytes()).hexdigest()==expected
print(json.dumps(record,indent=2))
