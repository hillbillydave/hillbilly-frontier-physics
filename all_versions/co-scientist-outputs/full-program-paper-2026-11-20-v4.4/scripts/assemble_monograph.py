"""Integrate the author's FC1–FC12 policy into frozen v4.3; no data/outcome access."""
from pathlib import Path
import re,csv,json,hashlib,difflib
from formal_sections import audit,FIELDS
P=Path(__file__).resolve().parent.parent;BASE=P.parent/'full-program-paper-2026-11-19-v4.3/full_paper.md';old=BASE.read_text();text=old
expected='3bf06408af03aeaabff960ff5acc977bf0d15930a43bb22acad507428bb4a7bc';assert hashlib.sha256(old.encode()).hexdigest()==expected
checks=[]
def ck(n,c):
 if not c:raise AssertionError(n)
 checks.append(dict(name=n,passed=True))
def once(a,b):
 global text
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,b,1)
once('Version 4.3 · 19 November 2026','Version 4.4 · 20 November 2026')
for a,b in [('No new full ZIP is produced for v4.3.','No new full ZIP is produced for v4.4.'),('including the present v4.3 edition','including the present v4.4 edition'),('this version 4.3 monograph','this version 4.4 monograph')]:
 if a in text:once(a,b)
once('Physical alignment, informational gravity, propulsion and observational confirmation are not established.','The Framework Consolidation and Frontier Closure Program makes reference selection, continuum/truncation limits, projection robustness and predictive-observable construction explicit, with a six-category register of identified obligations and no promotion of open programs to proved physics. Physical alignment, informational gravity, propulsion and observational confirmation are not established.')
section=(P/'sections/frontier_closure.md').read_text()
def contract(m):
 cat=m[1]
 vals=['The declared candidate/model, admissible class, reference convention and the local restrictions below.','The named frontier item, dependency record and error/freeze requirements.','This subsection specifies an obligation or scope rule; it does not assert its physical completion.','Use the linked proofs where present; discharge the remaining construction, uniform-bound or empirical obligations.','Meet the explicit local criterion with all required inputs and tolerances fixed in advance.','An in-domain counterexample or a violated registered criterion defeats the stated claim; a classification label supplies no proof.',cat+'; no completion inferred from adoption of the program.']
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,vals))
section=re.sub(r'\[\[CONTRACT:([^\]]+)\]\]',contract,section);assert '[[' not in section
once('## Authorship, development history, tool use and declarations',section+'## Authorship, development history, tool use and declarations')
# Extend rather than rewrite the old frontier table and its qualified theorem statuses.
a=text.index('### 25.1.');z=text.index('### 25.2.',a);part=text[a:z]
anchor='| T5 Variational Emergence |'
extra='| T4F Reference Selection | Open program | Derive a physical modular/reference rule; H-K and HA4 remain tracked inputs |\n| T4G Continuum/Truncation Limit | Open program | Define compatible refinement and prove convergence/error control, not just high finite-N alignment |\n| T4H Projection Invariance | Robustness program | Control the admissible projection class and variance/error retention, not score variation alone |\n| T8E Observable Prediction | Open program | Supply a calibrated frozen observable bridge; no alternative active endpoint is introduced |\n'
assert part.count(anchor)==1;part=part.replace(anchor,extra+anchor);text=text[:a]+part+text[z:]
# Register primary categories at the obligation level, not as a fabricated clause-completeness audit.
categories=['Proven Theorem','Conditional Theorem','Tracked Assumption','Robustness Program','Open Theorem Program','Falsification Program'];rows=[]
def add(i,label,cat,loc,dep,gate,lim):
 rows.append(dict(id=i,item=label,primary_classification=cat,manuscript_locator=loc,dependencies=dep,required_evidence_or_control=gate,scope_limit=lim))
proofs=[('T1','Matter–state detectability','Chapter 4'),('T2','Controlled transverse reduction','Chapter 5'),('T3','Observable reduction umbrella: only T3A–T3E','Chapter 6'),('T3A','Exact Gibbs entropy split','6.1–6.2'),('T3B','Observable derivative decomposition','6.3'),('T3C','Pinsker response bound','6.4'),('T3D','Adjoint-span exact closure criterion','6.5'),('T3E','Lipschitz trajectory error','6.6'),('T4C','Fixed-reference covariance alignment identity','Chapter 10'),('T4D','Weak-static limiting reduction threshold','Chapters 9–11'),('T4E.2','Centered signed maximum alignment','12.2')]
for i,label,loc in proofs:add(i,label,'Proven Theorem',loc,'Each local mathematical hypothesis','Use the existing written proof within its domain','Not physical source selection, universal preparation response, arbitrary-history reduction or empirical confirmation')
for i,label,loc in [('CT-SEGMENT','Application of the aligned one-sided state certificate','7.5'),('CT-REFERENCE','Application of reference moment-continuity bound','12.6'),('CT-MEMORY','Application of the exponential-kernel remainder estimate','14.2')]:add(i,label,'Conditional Theorem',loc,'Additional local model/history/nondegeneracy premises','Verify the stated premises and error/domain constants before applying the proved implication','The implication is proved; its physical applicability and numerical tolerance are not thereby verified')
programs=[('T3.6','Maximal reduction domain','6.8'),('T4A','Physical source construction','Chapter 8'),('T4B','Physical alignment emergence','Chapter 9'),('T4E','Typed matter-to-source mapping','Chapter 12'),('T4E.1','Controlled coarse-graining and embedding','12.1'),('T4F','Physical reference selection','FC1'),('T4G','Continuum/truncation limit','FC4'),('T5','Variational emergence umbrella','Chapters 13–14'),('T5A','Action existence','Chapter 13'),('T5B','Memory/noise elimination','Chapter 14; FC7'),('T6','Joint state–reference–metric theory','Chapters 15–17'),('T6A','Joint constrained variation','Chapter 15; FC8'),('T6B','Constraint propagation','Chapter 16; FC8'),('T6C','Physical reference dynamics','Chapter 17; FC8'),('T7','Informational gravity matching','Chapters 18–20'),('T7A','Derived coupling structure','Chapter 18'),('T7B','Newtonian/GR limit','Chapter 19'),('T7C','Controlled physical deviations','Chapter 20'),('T8E','Predictive observational bridge','22.3; FC10')]
for i,label,loc in programs:add(i,label,'Open Theorem Program',loc,'Local proof/domain requirements; HA and FC gates where applicable','Supply the missing derivation, validity/error domain and required physical matching','Component identities, adopted programs and synthetic checks do not complete this program')
for i,label,loc in [('T4H','Projection invariance','FC3'),('RB-REFERENCE','Reference uncertainty robustness','12.6; FC1'),('RB-SMEARING','Smearing profile robustness','12.7; FC5'),('RB-GENERATOR','Generator-dependent dynamical robustness','12.8; FC6')]:add(i,label,'Robustness Program',loc,'Declared nontrivial admissible class; positive variance and error control','Prove the appropriate uniform sensitivity bound against a justified predeclared tolerance','A finite grid, discarded-variance artifact or vacuous frozen-geometry score is insufficient')
for i,label,loc in [('T8','Empirical validation umbrella','Chapters 21–24'),('T8A','Cohort eligibility and exposure gate','Chapter 21'),('T8B','Completed externally frozen protocol','Chapter 22'),('T8C','Held-out testing','Chapter 23'),('T8D','Independent empirical replication','Chapter 24')]:add(i,label,'Falsification Program',loc,'Eligibility; HA5; externally frozen approved protocol','Execute and report the specified prospective test or replication without outcome-driven tuning','No outcomes, registration, declaration or independent replication supplied by this edition')
# Original assumption and failure-mode rows survive with distinct identifiers.
for line in old.splitlines():
 m=re.match(r'\| (HA\d+(?: / H-K)?) \| ([^|]+) \| ([^|]+) \|',line)
 if m:add(m[1].split(' /')[0],m[2].strip(),'Tracked Assumption','12.10',m[1],'Supply evidence/domain/error bound for this premise',m[3].strip())
 m=re.match(r'\| (F\d+) \| ([^|]+) \| ([^|]+) \|',line)
 if m:add(m[1],m[2].strip(),'Falsification Program','12.11','Candidate and auxiliary hypotheses','Apply the named candidate-specific failure rule',m[3].strip())
fc_cats={1:'Open Theorem Program',2:'Open Theorem Program',3:'Robustness Program',4:'Open Theorem Program',5:'Robustness Program',6:'Robustness Program',7:'Open Theorem Program',8:'Open Theorem Program',9:'Falsification Program',10:'Open Theorem Program',11:'Falsification Program',12:'Falsification Program'}
for n,label in enumerate(['Reference selection','Source selection','Projection invariance','Continuum/truncation limit','Smearing robustness','Generator robustness','Memory elimination','Joint state–metric program','Gravity quarantine','Observable prediction','Preregistration lock','Replication requirement'],1):add('FC'+str(n),label,fc_cats[n],'25.5 / FC'+str(n),'Named T/HA/F counterparts are separate records','Meet the local success criterion and respect its failure scope','Adoption of a requirement is not its scientific or empirical completion')
controls=[('H-K','K=beta H_info approximately beta H_phys, modulo declared identity convention','FC1; 12.4','HA3','Norm/domain/energy units and approximation tolerance REQUIRED — UNSET for a physical candidate'),('CTRL-REF','Physical reference rule and uncertainty class','FC1','T4F; HA4','Selection/identity convention, admissible class and epsilon_sigma REQUIRED — UNSET'),('CTRL-TRUNC','Physical embedding, truncation and convergence budget','FC2; FC4','T4G; HA1; HA2','Compatible refinement, N_min, regulator/order-of-limits and error budget REQUIRED — UNSET'),('CTRL-RETAIN','Minimum covariance-variance retention','FC2','HA2','Physical-candidate tau_ret REQUIRED — UNSET'),('CTRL-PROJ','Projection admissible class and tolerance','FC3','T4H','Physical-candidate class and epsilon_Pi REQUIRED — UNSET'),('CTRL-SMEAR','Smearing support, measure, class and tolerance','FC5','HA7','Physical-candidate class and epsilon_w REQUIRED — UNSET'),('CTRL-GEN','Dynamical model class and robustness norm/tolerance','FC6','HA6','Physical-candidate class, fixed/rederived quantities and epsilon_L REQUIRED — UNSET'),('CTRL-MEM','Memory/history validity domain and total error budget','FC7','T5B','Physical-candidate kernel, horizon, history norm and epsilon_R REQUIRED — UNSET'),('CTRL-PROXY','Prediction bridge and uncertainty/calibration','FC10; 22.3','HA5; T8E','Physical proxy function/parameters/covariance REQUIRED — UNSET'),('CTRL-ENDPOINT','Single future-block variance target','22.4','T8B','Selected in the draft with divisor n; no post-freeze spectral/QSTF alternative'),('CTRL-ELIG','Exposure declarations and cohort eligibility','21; FC11','T8A','Investigator declarations, approval, origins, cadence/span and exclusions REQUIRED — UNSET'),('CTRL-TEST','Decision thresholds, power and multiplicity','22.5–22.6; FC11','T8B','Numerical statistical/effect-size thresholds and joint calibration REQUIRED — UNSET'),('CTRL-FREEZE','External registration and immutable version','22.2; FC11','T8B','Author approval, canonical artifact membership and public registration REQUIRED — UNSET'),('CTRL-REPL','Independent replication design','24; FC12','T8D','Independent cohort/design and registered agreement/tolerance rule REQUIRED — UNSET')]
for i,label,loc,dep,gate in controls:add(i,label,'Tracked Assumption',loc,dep,gate,'A documented control choice or unresolved input, not proof of physical adequacy; no value invented here')
ck('six_allowed_categories_only',all(r['primary_classification'] in categories for r in rows))
ck('unique_register_identifiers',len({r['id'] for r in rows})==len(rows))
ck('all_twelve_FC_identifiers_registered',all('FC'+str(n) in {r['id'] for r in rows} for n in range(1,13)))
ck('HA1_HA7_retained_and_registered',all('HA'+str(n) in {r['id'] for r in rows} for n in range(1,8)))
ck('F1_F12_retained_and_registered',all('F'+str(n) in {r['id'] for r in rows} for n in range(1,13)))
ck('T4F_T4G_T4H_T8E_explicit',all(i in {r['id'] for r in rows} and i in section for i in ['T4F','T4G','T4H','T8E']))
ck('all_register_fields_nonempty',all(all(str(v).strip() for v in r.values()) for r in rows))
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',text,re.S);it=iter(newmath)
ck('all_prior_displays_preserved_in_order',all(any(c==m for c in it) for m in oldmath))
ck('all_prior_scope_contracts_preserved',all(c in text for c in re.findall(r'^\*\*Assumptions\.\*\*[^\n]+',old,re.M)))
refs=lambda s:re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M)
ck('bibliography_entries_unchanged',refs(old)==refs(text))
def numbered(s):
 out={}
 for label in re.finditer(r'^\((\d+)\)$',s,re.M):out[label[1]]=list(re.finditer(r'\$\$(.*?)\$\$',s[:label.start()],re.S))[-1][1]
 return out
ck('all_32_legacy_numbered_equations_unchanged',numbered(old)==numbered(text) and len(numbered(text))==32)
start='## 22. T8B';end='## 23. T8C'
ck('entire_active_protocol_chapter_unchanged',old[old.index(start):old.index(end)]==text[text.index(start):text.index(end)])
ck('standalone_unregistered_template_bit_identical',(P/'pulsar_preregistration_template.md').read_bytes()==(BASE.parent/'pulsar_preregistration_template.md').read_bytes())
coverage=audit(text);ck('all_sections_have_seven_fields',coverage['all_sections_have_seven_fields'])
ck('all_25_main_chapters_preserved',re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26))))
ck('no_unexpanded_contract_placeholders','[[CONTRACT' not in text)
ck('fixed_alignment_generator_vacuity_explicit','identically zero by bookkeeping' in section)
ck('local_action_not_inferred_from_memory_bound','not a sufficient proof that a local effective action' in section)
ck('raw_data_reexecution_not_called_independent_replication','not by itself independent empirical validation' in section)
ck('finite_N_one_degeneracy_guard','N=1 has no nonconstant modular observable' in section)
ck('diagram_not_functional_composition','not a proved functional composition' in section)
with (P/'frontier_register.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(P/'full_paper.md').write_text(text)
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
record=dict(revision='4.4',scope='Documentary/structural consolidation checks, not theorem proofs or physical validation',base_manuscript_sha256=expected,revised_manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),checks_passed=len(checks),all_pass=True,checks=checks,frontier_register_rows=len(rows),classification_categories=categories,prior_display_count=len(oldmath),new_display_count=len(newmath),section_contract_count=coverage['sections_checked'],parts=7,main_chapters=25,appendices=14,protocol_registered=False,cohort_accessed=False,empirical_test_performed=False,full_research_code_zip_created=False,universal_hidden_assumption_elimination_certified=False,LaTeX_compiled=False)
(P/'consolidation_checks.json').write_text(json.dumps(record,indent=2)+'\n');(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n')
(P/'revision_v4.4.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.3/full_paper.md',tofile='v4.4/full_paper.md')))
assert hashlib.sha256(BASE.read_bytes()).hexdigest()==expected
print(json.dumps(record,indent=2))
