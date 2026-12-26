"""Insert the agreed reconciliation into frozen v4.1; preserve all existing proofs/statuses."""
from pathlib import Path
import re,json,hashlib,difflib,subprocess
from formal_sections import audit,FIELDS
P=Path(__file__).resolve().parent.parent
BASE=P.parent/'full-program-paper-2026-11-19-v4.1/full_paper.md'
old=BASE.read_text();text=old
for script in ['verify_source_maps.py','verify_reconciliation.py']:
 subprocess.run(['python3',str(P/'scripts'/script)],check=True,stdout=subprocess.DEVNULL)
def once(a,b):
 global text
 if text.count(a)!=1:raise RuntimeError('Expected unique anchor: '+a[:100])
 text=text.replace(a,b,1)
def contract(a,d,t,p,status):
 vals=[a,d,t,p,'Verify the scoped component calculation and preserve the parent program and empirical gates.','An algebraic counterexample defeats a component claim; unsupported physical extrapolation defeats the broader interpretation.',status]
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,vals))+'\n\n'
def insert(anchor,title,a,d,t,p,status,body):
 block='### '+title+'\n\n'+contract(a,d,t,p,status)+body.strip()+'\n\n'
 once('\n'+anchor,'\n'+block+anchor)
once('Version 4.1 · 19 November 2026','Version 4.2 · 19 November 2026')
once('No new full ZIP is produced for v4.1.','No new full ZIP is produced for v4.2.')
once('including the present v4.1 edition','including the present v4.2 edition')
once('this version 4.1 monograph','this version 4.2 monograph')
once('Technical appendices retain the supporting benchmarks, counterexamples, computational checks and conditional gravity calculations in their proper evidentiary roles.','Technical appendices retain the supporting benchmarks, counterexamples, computational checks and conditional gravity calculations in their proper evidentiary roles. A scoped reconciliation independently reproduces two supplied two-qubit diagnostic sweeps, corrects their causal interpretation, and records finite-bath and variational identities without completing the physical source, action or gravity programs.')
once('Appendix L retains the superseded pre-v4.1 prospective protocol, not a second active endpoint.','Appendix L retains the superseded pre-v4.1 prospective protocol, not a second active endpoint. Appendix M records the scoped T4 diagnostic and T5–T7 algebraic reconciliation adopted in v4.2.')
insert('# Part IV.','12.13. Supplied two-qubit diagnostics and corrected closure interpretation',
 'The two diagonal qubit models, local thermal jumps, readout coefficients and reference protocols specified in Appendix M.1; no controlled physical truncation is supplied.',
 'Raw/projected covariance geometry, discarded variance, temporal resolvent and Frobenius closure residual.',
 'The twelve supplied rows reproduce, but neither source selection nor a bath-induced improvement of baseline alignment follows.',
 'Independent matrix evaluation and the coefficient-matching proof in Appendix M.2.',
 'Verified supplied-model diagnostics; T4 physical construction remains open.',r'''
Appendix M.2 gives the complete raw/projected diagnostics, discarded variance and sampled reference/smearing sensitivity. The two baseline raw squared alignments are $0.018581808$ and $0.178289430$, with closure residuals $0.742284800$ and $0.284102642$. Both projected scores equal one by construction and are not raw alignment results.

All relevant operators are diagonal. Thus $[H,K_{\mathrm{ref}}]=0$, and the longitudinal interaction has no effect on these diagonal diagnostics. For nonzero modular weights, closure holds exactly when the actual rates $\lambda_m=\lambda_p$, not necessarily when the supplied coefficients $\gamma_m=\gamma_p$. The identity coefficient does not obstruct the span condition. Matching the bath temperature is insufficient. Because both baselines use the same reference and unsmeared alignment has no generator argument, the baseline increase comes from changing the readout. The local thermal generators and joint readouts remain supplied, not microscopically derived. These negative/diagnostic results are not a universal no-go or an empirical test.
''')
insert('## 14.','13.1. Finite Gaussian bath: a scoped action component',
 'Finite harmonic bath, linear position coupling H_int=-qB, factorized thermal bath and a finite regular history interval, as specified in Appendix M.3.',
 'Influence functional F=exp(i S_IF/hbar), doubled histories and oscillator susceptibility/noise kernels.',
 'The supplied Gaussian bath admits the displayed exact influence action; identification with the informational reduced action is not established.',
 'Gaussian cumulant evaluation, driven-oscillator sign check and potential completion of square in Appendix M.3.',
 'Exact component derivation under supplied assumptions; general T5A remains open.',r'''
The influence functional is the exponential of its influence action, not the action itself. With the explicit coupling convention in Appendix M.3, the retarded action term has positive sign. The noise kernel there includes its stated $\hbar$ factor. The oscillator susceptibility can change sign in time; its sine kernel is not generally pointwise nonnegative. A nonnegative exponential friction kernel is a different object.

The position-response to friction rewriting must retain the potential shift and initial-slip term. For a bare harmonic system without a counterterm, strict confinement requires $m\omega_0^2>\sum_k c_k^2/(m_k\omega_k^2)$. Exact Gaussian bath integration requires no weak-coupling expansion but does not establish this stability condition. No microscopic identification of the system coordinate with the T3 informational coordinate is supplied.
''')
insert('# Part V.','14.2. Two proved estimates and their non-implications',
 'For the kernel estimate: gamma nonnegative, positive cutoff and a C1 history on the finite interval. For the separate response estimate: positive constant damping and bounded remainder.',
 'Drude convolution discrepancy, initial layer and first-order observable trajectory error.',
 'The two estimates below are exact within their hypotheses; neither certifies noise replacement or reduced-state convergence.',
 'Subtraction inside the convolution and variation of constants; full derivations in Appendix M.4.',
 'Scoped inequalities proved; microscopic memory/noise elimination remains open.',r'''
For $K_D(u)=2\gamma\omega_ce^{-\omega_cu}$ on $u\ge0$,

$$
\left|\int_0^tK_D(u)f(t-u)\,du-2\gamma f(t)\right|
\le\frac{2\gamma}{\omega_c}\|f'\|_{\infty,[0,t]}+2\gamma e^{-\omega_ct}|f(t)|.
$$

The derivative and initial-layer terms cannot be dropped. Separately, for equal initial data and $\dot e+\alpha e=r$, $\alpha>0$,

$$
|e(t)|\le\frac{1-e^{-\alpha t}}{\alpha}\|r\|_{\infty,[0,t]}.
$$

The first-order response is a supplied comparison model, not a derived reduction of the second-order oscillator. Its bound concerns an observable trajectory, not a density-matrix distance. A cutoff-dependent noise variance or an uncontrolled history class is not bounded by these formulas. Appendix M.4 states the finite-time and weak-damping limits without converting them into a general Markovian theorem.
''')
insert('## 16.','15.1. Constrained-action and metric-variation corrections',
 'The candidate full-rank finite-fiber action and fixed-fiber metric conventions in Appendix M.5; all action coefficients and matter/bath content remain inputs.',
 'Multiplier variations, dependent-variable elimination, modular Frechet derivative and metric stress.',
 'The constrained variation must include both multiplier and constraint variations; its Einstein term remains postulated.',
 'Direct variation and the fixed-fiber volume variation in Appendix M.5.',
 'Conditional algebraic audit; T6A remains open.',r'''
Both $\langle\delta\lambda,\mathcal C\rangle$ and $\langle\lambda,\delta\mathcal C\rangle$ are required; a metric-dependent pairing must also be varied. Eliminating $K=-\ln\sigma$ is a legitimate alternative to a modular multiplier. The noncommuting derivative is the Fréchet derivative, not a product $-\sigma^{-1}\delta\sigma$ unless the perturbation commutes with $\sigma$.

For the stress convention $T_{\mu\nu}=-2(\sqrt{-g})^{-1}\delta S_{\mathrm{nongrav}}/\delta g^{\mu\nu}$, a supplied $R/(2\kappa)$ term gives $G_{\mu\nu}=\kappa T_{\mu\nu}$. A density $-\alpha D(\rho\Vert\sigma)$ contributes $T_{\mu\nu}^{\mathrm{info}}=-\alpha Dg_{\mu\nu}$ only under the declared absence of additional explicit metric dependence. Neither formula supplies the missing matter, bath, transport or reference response. Appendix M.5 records the full restrictions.
''')
insert('## 17.','16.1. Constraint propagation and conditional Noether accounting',
 'A specified reference evolution and, separately, a complete diffeomorphism-invariant action with all dynamical sectors on shell.',
 'Trace/modular preservation, total stress and lower-index subsystem exchange Q_nu.',
 'Component trace/modular preservation and a conditional total-stress identity do not establish consistency of an unspecified coupled theory.',
 'Trace preservation, differentiation of K=-ln sigma and the on-shell diffeomorphism identity in Appendix M.5.',
 'Conditional component identities; T6B remains open.',r'''
A trace-preserving reference generator preserves unit trace. Along a strictly positive trajectory, defining $K=-\ln\sigma$ preserves modular consistency. Neither proves propagation of every state/metric constraint. An implicit normalized stationarity equation for $\rho$ is not an evolution law or a dynamical propagation theorem.

For an assumed complete covariant action, the on-shell Noether identity gives total stress conservation. For a subsystem defined by $\nabla^\mu T_{\mu\nu}=Q_\nu$, bath omission does not force nonzero exchange. In FLRW with the lower-index convention, $\dot\rho+3H(\rho+p)=-Q_0$. A physical source/bath model must determine the exchange rather than set it by analogy.
''')
insert('# Part VI.','17.2. Reference transport, full rank and volume-weighted adjoints',
 'The finite-dimensional reference domain and spacetime-volume pairing of Appendix M.5.',
 'Physical reference selection, coordinate time derivative, Hilbert-space transport and strict positivity.',
 'The proposed reference law remains supplied; volume weighting and modular dependence must be retained.',
 'Integration by parts and the identity-evolution counterexample in Appendix M.5.',
 'Algebraic requirements recorded; T6C remains open.',r'''
The pairing $\int\sqrt{-g}\,\operatorname{Tr}(\Lambda_{\mathrm{ref}}\partial_t\sigma)$ produces the adjoint time derivative $-(\sqrt{-g})^{-1}\partial_t(\sqrt{-g}\Lambda_{\mathrm{ref}})$, subject to endpoint conditions. A covariant clock/foliation and internal-space transport are still required, even for a finite-dimensional bundle. Primitivity is not necessary merely to preserve full rank; identity evolution already preserves a full-rank initial state. Division by the entropy coupling $\alpha$ requires $\alpha\ne0$, and the state stationarity equation can be implicit. None of these algebraic statements derives a physical reference generator.
''')
insert('## 19.','18.1. Postulated Einstein terms are not informational emergence',
 'The candidate Einstein-Hilbert plus relative-entropy action in Appendix M.5.',
 'Input curvature operator, derived equations of a postulated action and missing microscopic matching.',
 'An Einstein equation obtained by varying an inserted Einstein-Hilbert term is conditional action algebra, not completion of T7A.',
 'Identify the action input and distinguish its variation from derivation of its operator content.',
 'T7A remains open.',r'''
The candidate $R/(2\kappa)$ term supplies the Einstein operator in advance. Its variation does not derive curvature dynamics from informational reduction or establish a state-induced nonminimal coupling. Appendix M.6 retains this distinction and does not import the conditional scalar-tensor, lapse or exploratory branches as completed proofs.
''')
insert('## 20.','19.1. Weak-field matching needs equations and solution control',
 'A still-to-be-specified closed theory, physical metric, source regime, boundary/gauge choices and controlled small parameters.',
 'Candidate GR expansion, source remainder and solution error.',
 'An expansion ansatz or assumed small source correction alone is not a derived GR/Newtonian limit.',
 'Discharge the source, constraint and solution estimates identified in Appendix M.6.',
 'T7B remains open.',r'''
A candidate expansion about a GR background must be justified by the equations. Weak informational coupling and weak gravitational field are distinct assumptions unless a model relates them. Source-error bounds require additional domain and boundary estimates before becoming potential or trajectory bounds. Equality of the two static scalar metric potentials is not an unrestricted gauge choice in the presence of anisotropic stress. No numerical remainder constant or Newtonian matching proof is supplied by this reconciliation.
''')
insert('# Part VII.','20.1. Vanishing deviations are admissible outcomes',
 'A controlled matched theory would be needed to assess physical departures.',
 'Zero departure, reference/bath stress and candidate Yukawa structures.',
 'A nonzero deviation is not a success requirement; neither entropy equilibrium nor a written Yukawa ansatz determines the full gravitational response.',
 'Retain the separate matching and total-stress obligations in Appendix M.6.',
 'T7C remains open.',r'''
Even $D(\rho\Vert\sigma)=0$ does not alone eliminate reference, bath or constraint stress. A Yukawa expression does not derive its field equation, physical source normalization or Newtonian amplitude. Appendices C, H and K remain scoped records, and Appendix L remains inactive planning history. No observational departure is claimed.
''')
# Add full derivations and generated tables, with an explicit seven-field contract at every new heading.
app=(P/'sections/reconciliation.md').read_text()
tables=(P/'sections/reconciliation_tables.md').read_text().strip().split('\n\n')
assert len(tables)==2
app=app.replace('[[_TABLE_1_]]',tables[0]).replace('[[_TABLE_2_]]',tables[1])
metadata={
'M':('The supplied finite models and action conventions; each subsection has its own domain.','Diagnostic reproduction, component identities and unfulfilled physical bridges.','Only the stated component results are established; parent physical programs remain open.','The explicit derivations and independent finite-model checks below.','Scoped reconciliation record; not physical completion.'),
'M1':('The supplied two-qubit, finite-bath and candidate-action inputs listed below.','Fixed reference, local thermal jumps and approximation/assumption ledger.','These inputs define distinct scoped models, not a derived unified microscopic theory.','Explicit specification and separation of the model classes.','Supplied-model specification; physical assumptions unresolved.'),
'M2':('Positive reference/source variances; the exact finite generators and sampled settings in M.1.','Raw/projected alignment, discarded variance, geometric eta and Frobenius residual.','Twelve rows reproduce and the nondegenerate two-direction closure criterion is equality of actual relaxation rates.','Matrix evaluation, covariance decomposition and coefficient matching.','Verified finite-model diagnostics and conditional algebraic equivalence.'),
'M3':('Finite harmonic bath, linear position coupling, factorized thermal preparation and regular finite histories.','Influence action/functional, retarded susceptibility, noise kernel and confinement.','The displayed Gaussian bath action and potential identity hold without a weak-coupling expansion.','Gaussian generating functional, oscillator response and completion of square.','Exact supplied-model component derivation; T4 and general T5 bridges open.'),
'M4':('C1 finite histories and positive cutoff; separately bounded forcing and positive constant scalar damping.','Kernel discrepancy, initial layer and observable trajectory error.','The two displayed inequalities hold on their stated domains, without a state/noise-replacement conclusion.','Mean-value estimate, elementary integration and variation of constants.','Proved scoped inequalities; general memory/noise elimination open.'),
'M5':('Full-rank finite fibers, the postulated base action, declared metric pairing and stated boundary conditions.','Modular Frechet derivative, constrained variation, stress and subsystem exchange.','The displayed component variations and conditional accounting identities do not close the joint physical theory.','Direct variation, integration by parts and conditional on-shell symmetry argument.','Conditional algebraic audit; physical T6 remains open.'),
'M6':('A postulated Einstein-Hilbert term is distinguished from the missing microscopic construction.','Curvature matching, source/solution remainders and physical departures.','The supplied action and candidate expansions do not establish T7A-T7C.','Identify the remaining source, boundary, gauge and solution-control obligations.','Open T7 programs; no derived gravitational prediction.'),
'M7':('The unchanged v4.1 empirical protocol and the stated verifier coverage limits.','Active variance proxy, verifier scopes and held-out gates.','Reconciliation checks do not meet physical or empirical completion gates.','Preservation of the protocol plus explicitly limited reproduction records.','T8 remains gated; no held-out access or registration.')}
for key,args in metadata.items():
 a,d,t,p,s=args;app=app.replace('[[CONTRACT_'+key+']]',contract(a,d,t,p,s).strip())
assert '[[' not in app
once('## References',app+'\n\n## References')
# Keep earlier verification records historical; add rather than rewrite them.
newlog='### J.8. v4.2 reconciliation checks and non-completion\n\n'+contract('The independently evaluated finite fixtures and frozen v4.1 manuscript.','Retained verifier scopes, new checks and preservation checks.','The new edition integrates agreed corrections without completing physical or empirical gates.','Edition-local scripts and JSON records reproduce the listed diagnostics.','Documentary verification record, not physical confirmation.')+'The new `verify_reconciliation.py` reproduces twelve supplied two-qubit rows and checks the scoped algebraic identities in Appendix M. The 32 retained theorem checks and 24 earlier source-map checks remain separate suites. No full archive, outcome analysis or registration is performed.\n\n'
once('## Appendix K.',newlog+'## Appendix K.')
# Clarify the still-active endpoint without rewriting the historical appendix.
once('The active v4.1 draft selects only the variance proxy in Chapter 22;','The active variance-proxy draft in Chapter 22 is retained without endpoint changes in v4.2;')
coverage=audit(text);assert coverage['all_sections_have_seven_fields'],coverage
(P/'full_paper.md').write_text(text)
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
# Protocol is deliberately bit-identical to the previously unregistered draft.
protocol=BASE.parent/'pulsar_preregistration_template.md'
assert (P/'pulsar_preregistration_template.md').read_bytes()==protocol.read_bytes()
def numbered(s):
 found={};displays=list(re.finditer(r'\$\$(.*?)\$\$',s,re.S))
 for label in re.finditer(r'^\((\d+)\)$',s,re.M):
  m=[m for m in displays if m.end()<=label.start()][-1];found[int(label[1])]=m[1].strip()+s[m.end():label.start()]
 return found
def entries(s):return re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M)
assert numbered(old)==numbered(text) and len(numbered(text))==32
assert entries(old)==entries(text)
# Every original display equation is preserved verbatim as an ordered subsequence.
original_math=re.findall(r'\$\$(.*?)\$\$',old,re.S);new_math=iter(re.findall(r'\$\$(.*?)\$\$',text,re.S))
for block in original_math:assert any(candidate==block for candidate in new_math)
# All original seven-field contract paragraphs, including status fields, remain verbatim.
old_contracts=re.findall(r'^\*\*Assumptions\.\*\*[^\n]+',old,re.M)
assert all(c in text for c in old_contracts)
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
assert len(re.findall(r'^# Part [IVX]+\.',text,re.M))==7
ids=set(re.findall(r'^#{3,4}\s+(\d+\.\d+(?:\.\d+)?)',text,re.M));ch=set(re.findall(r'^## (\d+)\.',text,re.M));aps=set(re.findall(r'^## Appendix ([A-Z])\.',text,re.M));asi=set(re.findall(r'^###\s+([A-Z]\.\d+)',text,re.M))
missing=dict(sections=sorted(set(re.findall(r'\bSection (\d+\.\d+)',text))-ids),chapters=sorted(set(re.findall(r'\bChapter (\d+)',text))-ch),appendices=sorted(set(re.findall(r'\bAppendix ([A-Z])\b',text))-aps),appendix_sections=sorted(set(re.findall(r'\bAppendix ([A-Z]\.\d+)',text))-asi))
assert not any(missing.values()),missing
record=dict(revision='4.2',base_manuscript_sha256=hashlib.sha256(old.encode()).hexdigest(),revised_manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),parts=7,main_chapters=25,appendices=len(aps),section_contract_count=coverage['sections_checked'],all_sections_have_seven_fields=True,original_numbered_equations_preserved=32,all_original_display_equations_preserved=True,reference_entries_unchanged=True,all_original_scope_contracts_and_statuses_preserved=True,preregistration_template_bit_identical=True,cohort_accessed=False,protocol_registered=False,empirical_test_performed=False,full_research_code_zip_created=False,explicit_cross_references_resolve=True,cross_reference_missing=missing,LaTeX_compiled=False)
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n')
(P/'revision_v4.2.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.1/full_paper.md',tofile='v4.2/full_paper.md')))
print(json.dumps(record,indent=2))
