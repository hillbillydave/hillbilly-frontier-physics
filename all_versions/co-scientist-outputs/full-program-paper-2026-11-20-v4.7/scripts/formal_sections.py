"""Attach a seven-field scope contract to every document section, including records.
Contracts classify existing claims; they do not turn program targets into theorems.
"""
import re
FIELDS=['Assumptions','Definitions','Theorem Statement','Proof or Proof Obligation','Success Criteria','Failure Criteria','Current Status']
# Family premises and definitions are inherited explicitly by their subsections;
# each section's full equations, additional restrictions and derivation follow its contract.
FAMILIES={
1:('Documentary declaration and source-specific attribution, not a physical hypothesis.','Framework components, theorem ladder and eight evidentiary roles.','Framework architecture is attributed to David E. Blackwell; physical completion is not asserted.','Documentary scope declaration'),
2:('A specified observation channel, differentiability and local regularity where invoked.','Likelihood, score, Fisher metric and their declared observation map.','Information geometry alone does not identify a physical spacetime metric.','Scoped mathematical construction'),
3:('Full-rank reference, nonconstant modular operator and the stated protocol/domain.','Signed coordinate, reference energy and informational contrast.','Reference and coordinate choices change the meaning of the reduction.','Exact kinematics; physical reference selection conditional'),
4:('Finite-dimensional differentiable CPTP semigroups; nonzero source derivative; the stated preparation/measurement access.','Generator derivative, preparation, observable and finite-time susceptibility.','Some full-rank preparation and Hermitian observable have nonzero short-time response.','Proved under stated assumptions'),
5:('Uniform contraction or propagator control, bounded forcing and a regular coordinate domain.','Transverse coordinate, forcing, decay rate and propagator norm.','The forced-reduction estimate includes the inverse decay rate; a bare spectral gap is insufficient.','Proved conditional estimate'),
6:('Finite dimension, full-rank fixed reference, positive retained variance; local regularity and any extra hypotheses below.','Gibbs projection, retained/discarded entropy, adjoint observable and residual.','T3A–T3E hold in their declared domains; full-state reduction requires more hypotheses.','Proved fixed-reference results; domain extensions open'),
7:('The stated commuting thermal-reset model, positive rate and nonzero coupling; extra segment/state restrictions for certification.','Driven target, bare reference, susceptibility and reconstruction error.','Exact observable response and conditional state control are different claims.','Conditional benchmark theorem'),
8:('Matter, interaction, probe, bath and reference must be specified independently of the score.','Physical source operator and effective response law.','Deriving rather than choosing the source remains the target.','Open source-construction program'),
9:('Commuting thermal-reset setting, fixed reference and nonzero covariance for the weak-static quotient.','Squared covariance alignment and limiting entropy ratio.','The weak-static ratio is proved; physical alignment emergence remains open.','Mixed: limit theorem proved; physical emergence open'),
10:('Full-rank reference, positive K/source variances and covariance orthogonality; eta additionally needs nonzero aligned coefficient.','Centered covariance quotient, orthogonal remainder and eta.','The exact covariance decomposition gives the stated alignment identity.','Proved geometric identity'),
11:('The commuting weak-static theorem domain and nonzero aligned coefficient; additional local restrictions below.','Limiting error, tolerance, source classes and alignment tiers.','The exact threshold concerns the limiting entropy ratio, not arbitrary histories.','Proved asymptotic criterion; physical universality open'),
12:('A declared matter model and typed coarse-graining/embedding/projection; nondegeneracy wherever scores are used.','Finite observable representation, Hermitian source, covariance basis and robustness classes.','Physical construction is open; explicitly identified geometric lemmas are conditional mathematical results.','Open physical program with proved geometric components'),
13:('A specified microscopic description, admissible action class, sources and error domain.','Reduced action, auxiliary fields and physical-limit equations.','Derive an action rather than encode the desired scalar equation.','Open theorem program'),
14:('A specified elimination problem, causal kernel, history class, frequency/time domain and error norm.','Memory, noise, initial slip and a controlled local limit.','A local approximation requires a derived error estimate, not an assumed delta kernel.','Open theorem program'),
15:('Modular and normalization constraints, state admissibility and a specified metric/internal-space identification.','Linked rho, sigma, K and metric variations.','All four dependencies must be accounted for without treating sigma and K as unconstrained.','Open joint-variation program'),
16:('A candidate coupled theory and its symmetries, physical state domain and boundary data.','Constraint propagation, positivity and total stress accounting.','A candidate must preserve its physical and geometric constraints.','Open consistency program'),
17:('A physical reference protocol; component identities require differentiability, full rank and positive retained variance.','Reference evolution, modular response and moving-coordinate corrections.','Reference dynamics is open; the displayed component derivative is kinematic.','Mixed: component identity exact; physical dynamics open'),
18:('A justified microscopic/effective construction and a specified physical matter metric.','Allowed curvature couplings, coefficients and matching conventions.','The curvature structure must be derived, not inserted.','Open matching program'),
19:('Coupled background equations, source normalization and a controlled branch/domain.','Einstein limit, measured gravitational coupling and extra-field corrections.','A physical Einstein limit is not established by an assumed metric or action.','Open matching program'),
20:('A controlled matched theory, physical observables and quantified nuisance/truncation errors.','Observable deviations and discriminating baseline comparisons.','Measurable gravitational deviations remain to be derived.','Open prediction program'),
21:('Eligibility, prior exposure, dependence and investigator declarations must be resolved before confirmation.','Reserved cohort, access history and holdout eligibility.','Hashes and reservation alone do not prove blinding.','Open empirical gate'),
22:('An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset.','Single variance proxy, source pipeline, quadratic score and gated rank statistic.','This is a draft protocol, not predictions or a completed test.','Draft; not frozen or registered'),
23:('An eligible held-out block, frozen approved protocol and calibrated decision rule.','Confirmatory score, uncertainty and protocol deviations.','Run and report the frozen test without outcome-driven retuning.','Open empirical gate'),
24:('A prespecified replication design and appropriately independent data/analysis.','Replication independence, overlap and registered agreement criteria.','Software reproduction alone is not independent empirical replication.','Open empirical gate'),
25:('Each result retains its own stated domain; open programs are not completed by classification.','Frontier status, completion gates and unresolved physical bridges.','The physical source construction and validation chain remain open.','Scoped synthesis, not a new physical theorem')}
APP={
'A':('The specified two-level thermal model and fixed or explicitly varied reference protocol.','Thermal state, signed coordinate and exact component responses.','The thermal identities and conditional excitation do not supply a joint metric theory.','Exact/conditional benchmark results'),
'B':('A regular Fisher domain and the stated contraction, forcing and invariance hypotheses.','Transverse tube, invariant sector, entropy error and memory.','Conditional reduction does not imply universal scalar-relative entropy dominance.','Conditional results and explicit obstructions'),
'C':('The assumed independent-scalar nonminimal action and each stated branch/boundary condition.','Bulk variations, conditional Yukawa branch and input matter/metric normalization.','These are formal results of an assumed action, not informational gravity derived from T3.','Conditional mathematical gravity record'),
'D':('The local channel, Hessian, discretization or units hypotheses stated below.','The displayed information, energy or dimensional quantities.','The local algebra supports only the specified claim.','Local mathematical derivations'),
'E':('The specified fixed-rate commuting reset/control fixtures and declared initial-state domain.','Source-blind control, Gibbs curve and reconstruction certificate.','Fixed-rate control distinguishes observable closure from source excitation and state reconstruction.','Conditional benchmark/control record'),
'F':('The declared timing solution, smoothing/preprocessing algorithm and data restrictions.','Operational QSTF statistic and software estimand.','Descriptive verification does not identify physical proper time or predict held-out outcomes.','Recorded analysis construction, not physical validation'),
'G':('The stated radial ansatz, boundary conditions, discretization and fixed-forcing assumptions.','Model energy, terminal fields and conservative update.','Consistency/numerical results do not derive spacetime coupling.','Conditional model and numerical record'),
'H':('The explicitly assumed exploratory models and recorded provenance/coverage limits.','Application quantities, comparisons and rejected extrapolations.','No cross-application physical unification follows from these records.','Exploratory/failure record, not observational confirmation'),
'I':('The recorded selection, access and exposure history; declarations remain unsigned.','Reservation hashes and eligibility limitations.','Reservation is not proof of an unseen eligible cohort.','Documentary record; eligibility unresolved'),
'J':('The stated historical logs, source snapshots and coverage limitations.','Verification counts, archive versions and available code.','Software/provenance checks are not independent physical evidence.','Documentary verification record'),
'K':('Prescribed lapse/metric or assumed scalar action and all local restrictions.','Conditional replacement equations and missing informational matching.','The retained geometry constructions do not close the informational gravity bridge.','Conditional examples; physical bridge open'),
'L':('The pre-v4.1 planning context only; this is not the active registered protocol.','Historical absolute-residual target proposal.','This superseded draft is not an alternative endpoint after a new freeze.','Historical inactive planning record')}
CLAIMS={
'6.1':'The interior constrained information projection is unique and full rank.',
'6.2':'Relative entropy splits exactly into retained and discarded contributions.',
'6.3':'The scalar derivative is exactly the projected law plus its residual.',
'6.4':'Trace/operator duality and Pinsker bound the residual by the square root of discarded entropy.',
'6.5':'Universal zero observable residual is equivalent to the adjoint-span condition.',
'6.6':'The Lipschitz comparison propagates residual control into trajectory error.',
'6.7':'Observable closure alone does not establish reconstruction or attraction.',
'6.8':'Characterize sharp certificate domains without enlarging them by assertion.',
'7.1':'The supplied reset generator is CPTP and its driven target is not a redefined reference.',
'7.2':'The adjoint observable is affine in K, giving exact scalar closure.',
'7.3':'Linear susceptibility is nonzero precisely when the specified covariance is nonzero.',
'7.4':'Exact scalar closure can coexist with a large discarded-state error.',
'7.5':'The stated convex-mixture hypotheses give a uniform one-sided finite-source certificate.',
'7.6':'A sign-changing source can violate a homogeneous relative bound at a scalar zero.',
'9.1':'The stationary entropy quotient has the stated weak-source limit.',
'9.2':'The full-rank commuting entropy expansions prove that limit.',
'9.3':'Degeneracies and finite-source remainders restrict use of the limiting quotient.',
'10.1':'Centered covariance is an inner product only after removing the identity null direction.',
'10.2':'Orthogonal variance decomposition gives r squared equal to one over one plus eta.',
'10.3':'The summary separates exact geometry from its additional weak-static entropy consequence.',
'11.1':'The limiting entropy ratio equals geometric eta in the stated commuting setting.',
'11.2':'The tolerance condition is equivalent to the exact stated squared-alignment threshold.',
'11.3':'Physical universality requires a specified limiting family and remains open.',
'11.4':'The tiers are descriptive partitions, not physical transitions or certificates.',
'11.5':'The source classes are diagnostics; their stationary statements do not certify arbitrary histories.',
'12.1':'A coarse-graining, residual budget and typed observable representation must be constructed.',
'12.2':'The normalized centered signed optimizer is unique; identity and squared-sign freedoms remain otherwise.',
'12.3':'Projection containing K preserves its covariance and can inflate normalized alignment by discarding source variance.',
'12.4':'Matching informational and physical Hamiltonians is an additional assumption until justified.',
'12.5':'The named candidates are frozen benchmark constructions, not derived physical source laws.',
'12.5.1':'An imposed energy-aligned source is a control, not a source-selection test.',
'12.5.2':'The prescribed minimal free scalar defines an energy channel, but its operator embedding remains an input.',
'12.5.3':'The stated trace follows from the chosen canonical stress convention; improvements define different maps.',
'12.5.4':'Multi-channel coefficients and fitting rules must be fixed before confirmatory evaluation.',
'12.5.5':'A specified truncation illustrates projection-manufactured alignment, not physical or pulsar validation.',
'12.6':'A conditional moment bound is proved; physical reference robustness still needs a justified reference class.',
'12.7':'Uniform smearing robustness requires more than pure scaling or a sampled grid.',
'12.8':'Frozen geometric data have no independent generator dependence; dynamic robustness is a separate requirement.',
'12.9':'Real nonzero source rescaling leaves squared alignment invariant; zero scaling is degenerate.',
'12.10':'Each hidden assumption remains an explicit obligation, not a theorem.',
'12.11':'Failures have candidate- and auxiliary-assumption-specific falsification scope.',
'12.12':'All listed construction, robustness and empirical gates are required before a completion claim.',
'17.1':'The moving-reference derivative is exact kinematics, not a closed physical reference law.',
'22.1':'This variance-proxy plan is a draft with no registration or outcome evaluation.',
'22.2':'All scientific and administrative fields must be filled and externally frozen before outcome access.',
'22.3':'Alignment does not predict a timing variance without the missing proxy bridge.',
'22.4':'Only the specified future-block variance is the proposed operational target.',
'22.5':'The quadratic score needs a justified covariance/calibration model; rank is a gated secondary endpoint.',
'22.6':'Failure tests the registered pipeline conditional on auxiliary assumptions, not the entire framework.',
'22.7':'No execution or completion claim is permitted while eligibility and required fields remain unset.'}
PROVED={'6.1','6.2','6.3','6.4','6.5','6.6','7.1','7.2','7.3','7.5','9.1','9.2','10.1','10.2','10.3','11.1','11.2','12.2','12.3','12.9','17.1'}
OPEN={'6.8','11.3','12.1','12.7','12.12'}
def contract(title,level,context=None):
 key_match=re.match(r'(\d+(?:\.\d+)*)\.?\s',title);key=key_match[1] if key_match else None
 app=re.match(r'Appendix ([A-Z])\.',title);subapp=re.match(r'([A-Z])\.\d+',title)
 if level==1:
  a='The claims in this part retain their local hypotheses; no independent physical assertion is added.';d='The constituent theorem, program and record sections.';c='This part organizes the stated mathematical results and open obligations.';status='Organizational scope; local statuses apply'
 elif key:
  a,d,c,status=FAMILIES[int(key.split('.')[0])];c=CLAIMS.get(key,c)
  if key in PROVED:status='Proved only in the stated mathematical/model domain'
  if key in OPEN:status='Open; no completion asserted'
  if key=='12.6':status='Moment lemma proved; physical robustness open'
  if key=='12.4':status='Assumption; not a theorem of physical identification'
  if key=='12.5.1':status='Conditional geometric identity; sanity control only'
  if key=='12.5.5':status='Synthetic geometry demonstration only'
  if key in {'11.4','11.5'}:status='Diagnostic definition with scoped conditional consequences'
  if key=='7.6':status='Counterexample to an unrestricted relative claim'
 elif app or subapp or isinstance(context,str):
  letter=(app or subapp)[1] if (app or subapp) else context;a,d,c,status=APP[letter]
  if letter=='A' and (title.startswith('A.7') or title.startswith('A.8')):status='Component algebra retained; physical response/matching open'
  if letter=='B' and title.startswith('B.7'):status='No action-emergence theorem established'
 elif isinstance(context,int):
  a,d,c,status=FAMILIES[context]
 else:
  a='The documentary context and limitations explicitly stated in this manuscript.';d='The named records, credits or summary statements.';c='This section records scope or attribution; it asserts no independent scientific theorem.';status='Documentary statement, not a physical derivation'
 if 'Numerical illustrations' in title or 'Sampled behavior' in title:status='Sampled synthetic diagnostic, not a universal proof'
 open_status=any(s in status.lower() for s in ['open','draft','assumption']) and 'proved only' not in status.lower()
 documentary=any(s in status.lower() for s in ['documentary','organizational','record','diagnostic','synthetic'])
 if open_status:
  proof='The proof obligations below are required; no missing physical derivation is supplied.'
  success='Complete the stated derivation, domain and validation gates.'
  failure='An unmet gate, unsupported bridge or hidden tuning defeats the completion claim.'
 elif documentary:
  proof='The supplied definitions, computations or records support only the stated scope.'
  success='Preserve the declared provenance, definitions and evidentiary limits.'
  failure='Unsupported extrapolation, inconsistent records or undisclosed choices invalidate the interpretation.'
 else:
  proof='The local derivation below, with its extra restrictions, is part of the statement.'
  success='Establish the displayed identity or bound under every listed hypothesis.'
  failure='A within-hypothesis counterexample refutes the claim; violated hypotheses instead mean out of scope.'
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,[a,d,c,proof,success,failure,status+'.']))+'\n\n'

def formalize(text):
 pattern=re.compile(r'^(#{1,4}) ([^\n]+)\n',re.M);context=None
 def add(m):
  nonlocal context
  level=len(m[1]);title=m[2]
  if level==1 and not title.startswith('Part '):return m[0]
  main=re.match(r'(\d+)(?:\.|\s)',title);app=re.match(r'Appendix ([A-Z])\.',title)
  if main:context=int(main[1])
  elif app:context=app[1]
  elif level<=2:context=None
  return m[0]+'\n'+contract(title,level,context)
 return pattern.sub(add,text)

def audit(text):
 headings=list(re.finditer(r'^(#{1,4}) ([^\n]+)\n',text,re.M));missing=[];count=0
 for i,m in enumerate(headings):
  if len(m[1])==1 and not m[2].startswith('Part '):continue
  body=text[m.end():headings[i+1].start() if i+1<len(headings) else len(text)];count+=1
  absent=[f for f in FIELDS if '**'+f+'.**' not in body]
  if absent:missing.append({'section':m[2],'missing':absent})
 return {'sections_checked':count,'required_fields':FIELDS,'missing':missing,'all_sections_have_seven_fields':not missing}
