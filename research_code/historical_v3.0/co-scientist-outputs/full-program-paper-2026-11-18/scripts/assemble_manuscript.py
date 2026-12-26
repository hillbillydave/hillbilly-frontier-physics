"""Assemble a new full program draft; preserve every earlier checkpoint."""
from pathlib import Path
import re,json
P=Path(__file__).parent.parent
BASE=Path('co-scientist-outputs/research-program-paper-2026-11-17/research_program_paper.md').read_text()
parts={}
for match in re.finditer(r'^## (.+)\n',BASE,re.M):
 end=re.search(r'^## ',BASE[match.end():],re.M);stop=match.end()+end.start() if end else len(BASE)
 parts[match.group(1)]=BASE[match.end():stop]
def old(number,newnum,title=None):
 key=next(k for k in parts if k.startswith(str(number)+'. '));s=parts[key]
 s=re.sub(r'^(#{3,6}) '+str(number)+r'\.',lambda m:m[1]+' '+str(newnum)+'.',s,flags=re.M)
 return '## '+str(newnum)+'. '+(title or key.split('. ',1)[1])+'\n\n'+s

def module(path,num,title,replace=()):
 text=Path(path).read_text();lines=text.splitlines();out=[];skip_meta=True
 for line in lines[1:]:
  if skip_meta and (not line.strip() or (line.startswith('**') and 'November 2026' in line)):continue
  skip_meta=False
  if line.startswith('## ') and not re.match(r'## \d',line):
   if any(x in line.lower() for x in ['reproduction and preservation','reproducibility']):break
   # Unnumbered opening scope text becomes the chapter preface.
   continue
  if line.startswith('## '):
   line=re.sub(r'^## (\d+)\.?\s*',lambda m:'### '+str(num)+'.'+m[1]+' ',line)
  elif line.startswith('### '):
   line=re.sub(r'^### (\d+(?:\.\d+)*)\.?\s*',lambda m:'#### '+str(num)+'.'+m[1]+' ',line)
   if line.startswith('### '):line='#'+line
  elif line.startswith('#### '):line='#'+line
  out.append(line)
 text='\n'.join(out)
 text=text.replace('user-selected','selected').replace('user-approved','author-approved').replace('The user specified','The benchmark specification supplied').replace('this note','this section')
 text=re.sub(r'Section (\d+)\b',lambda m:'Section '+str(num)+'.'+m[1],text)
 for a,b in replace:text=text.replace(a,b)
 return '## '+str(num)+'. '+title+'\n\n'+text.strip()+'\n\n'

header='''# Hillbilly Frontier Physics: A Unified Research Framework, Mathematical Reconstruction, and Controlled Informational Response

**David E. Blackwell**  
Hillbilly Storm Chasers Research Division  
ORCID: 0009-0001-8447-9113

**Full working manuscript · 18 November 2026 · Version 2.0**

*Draft for human author and contributor review. This synthesis preserves attribution to Ian Beardsley for the joint resonance and three-dimensional field studies. Final authorship, affiliations, contributions, funding and competing-interest declarations require human approval. One framework is presented with distinct evidentiary layers; no established unified physical mechanism is claimed.*

## Abstract

Observer-dependent information geometry can be defined operationally without identifying it with physical spacetime. We consolidate the ODIM, ODIM-U, QSTF, Foundry and Hillbilly Frontier research program from its source audits through a source-responsive many-state reduction benchmark. A version-resolved register of 29 publication records anchors repairs to transformations, rate-coordinate identities, radial variations and computational implementations. The original nonminimal scalar/gravity sector yields checked bulk equations and a conditional mass-normalized Yukawa branch for an independent scalar; it does not yet solve the joint state–metric–reference theory. Relative entropy is quadratic at equal states, motivating a smooth signed modular-energy coordinate rather than a square-root prescription. Exact two-level thermal calculations separate population response from coherence and reveal the importance of the reference protocol. For many states, a Gibbs information projection gives an exact entropy decomposition, while an adjoint-generator criterion characterizes exact observable closure. Fixed-rate diagonal driving is source-blind. Source-dependent thermal-reset rates instead produce a nonzero susceptibility and an exactly closed scalar response. State reduction remains conditional: the inherited source coupling has a weak-static-source transverse-to-reduced entropy ratio near 48.778, whereas an energy-aligned coupling admits an all-history certificate below an illustrative 1% tolerance on a declared weak one-sided domain. Earlier collider, galaxy, resonance, optical and warp calculations remain within their audited scopes. A frozen QSTF workflow reproduces 728 exploratory sensitivity ratios with 76 regression tests; a reserved 13-source archival cohort remains unconfirmed and its measurement bodies are excluded from the accompanying archive. The result is a full mathematical and computational research checkpoint with reproducible source code, explicit counterexamples and unresolved physical matching conditions—not a derivation of gravity from information or an observational validation of the unified program.

**Keywords:** information geometry; relative entropy; modular energy; GKSL dynamics; observable closure; scalar–tensor models; reproducibility; Hillbilly Frontier Physics.

'''
intro=old(1,1)
intro=intro.replace('The present work consolidates the repairs and new computational work documented at the 17 November 2026 checkpoint.','The present work consolidates the repairs and computational work through 18 November 2026, extending the earlier 17 November draft with the original-action gravity checkpoint and signed-state reduction program.')
intro=intro[:intro.index('In this paper,')] + '''In this paper, we retain the measurement-first mathematical core and the operational QSTF definitions, then develop the original-action gravity branch and its unresolved composite closure. We follow the signed-coordinate construction through the two-level benchmark, controlled transverse estimates and the final observable-closure theorem. Fixed-rate and source-dependent many-state models expose both positive reductions and failures. The radial and application audits are then integrated with the software and access-history record. The final discussion identifies the physical assumptions still needed to connect these mathematical modules. The primary research priority is the gravity/state/reference bridge; confirmatory QSTF work remains separately gated.

'''
spacetime=old(5,5)
spacetime=spacetime.replace('They are not the joint variation of the original ODIM-U action [W09,W10].','They are not the joint variation of the original ODIM-U action [W09,W10]. The next section supplies the later independent-scalar bulk variation of its original nonminimal sector, while the joint composite state/metric/reference problem remains open.')
spacetime=spacetime.replace('No ghost-freedom claim for the original action follows from the replacement\'s kinetic sign.','No ghost-freedom claim for the original action follows from the replacement\'s kinetic sign. The later flat-background conditions likewise do not establish generic nonlinear stability.')
spacetime+='The following section supplies a source-normalized branch under explicit independent-scalar assumptions; equality to the composite informational model remains unproved.\n\n'

signed=r'''## 7. From relative entropy to a signed state coordinate

### 7.1. Why the original entropy identification changes perturbation order

At a full-rank equality reference, trace-preserving perturbations give no first-order relative entropy. Thus an independent scalar perturbation in the gravitational branch is not automatically the same variable as the original composite identification. In the binary example,

$$
D=2\epsilon^2+\frac43\epsilon^4+O(\epsilon^6),\qquad
\sqrt{2D}=2|\epsilon|+O(|\epsilon|^3).
$$

The proposed square-root repair has opposite one-sided derivatives and is not a smooth signed coordinate at equality. A genuine action reparameterization is different: substituting D=φ²/2 into a coupling F(D)=F_b+2βD yields F=F_b+βφ², and a kinetic term (∇D)² becomes φ²(∇φ)². One cannot retain the old linear coupling and constant kinetic coefficient by changing only the name of the variable.

### 7.2. The signed modular-energy construction

For a finite full-rank, non-maximally-mixed reference, let

$$
\sigma=e^{-K}/Z,\quad A=K-\operatorname{Tr}(\sigma K)I,
\quad v=\operatorname{Tr}(\sigma A^2)>0,
\quad n=\frac{\sigma A}{\sqrt v}.
$$

With the BKM logarithmic derivative, g_σ(n,n)=1 and g_σ(n,X)=Tr(XA)/√v. Consequently

$$
\phi=\frac{\operatorname{Tr}[(\rho-\sigma)A]}{\sqrt v}
$$

is smooth and signed, with φ(σ+un)=u and D(σ+un‖σ)=u²/2+O(u³). It measures one chosen informational direction, not the full relative entropy. At the maximally mixed reference, v=0 and this normalized K-based construction is undefined. A smooth scalar built only from jointly unitary-invariant state/reference data cannot select a nonzero linear functional on all traceless tangents there without additional directional structure.

### 7.3. Alternatives that did not supply the missing direction

The relative-entropy Hessian does not independently select a principal physical direction when compared with its own BKM metric: the corresponding raised Hessian at equality is the identity. Ordinary eigenvalues of a coordinate Hessian are not an invariant selection rule.

The proposed real flow ρ̇=−[K,ρ] also fails Hermiticity in general. The corrected unitary flow ρ̇=−i[K,ρ] preserves relative entropy to σ∝e⁻ᴷ and leaves equality fixed. A Gibbs eigenvalue deformation can respond, but is a different process. These failures motivate an explicit state/source/bath dynamics rather than a purely geometric assertion of excitation.

The signed coordinate is therefore a mathematical candidate. It does not itself derive a matter coupling or justify importing the earlier independent-scalar gravitational solution.

'''

observable=r'''## 10. Many-state geometry and the final observable-closure theorem

### 10.1. Exact Gibbs information projection

For a fixed nontrivial K and an interior mean modular energy, define

$$
\rho_*(\phi)=\arg\min_\rho\{D(\rho\Vert\sigma):
\operatorname{Tr}(\rho K)=\mu_0+\sqrt v\phi\}.
$$

The unique projection is exp[−(1−λ(φ))K]/Z_λ. The parameter exists locally because the modular variance is positive. Since logρ_*−logσ is affine in I and K, normalization and matched expectation give the exact identity

$$
D(\rho\Vert\sigma)=D_{\rm red}(\phi)+\Delta,
\quad D_{\rm red}=D(\rho_*\Vert\sigma),
\quad\Delta=D(\rho\Vert\rho_*)\ge0.
$$

This includes coherent states and requires no dynamics. In contrast to the qubit, N≥3 has N−2 transverse diagonal population directions as well as coherences. An affine line through σ is generally not the fixed-energy minimizer away from equality. For K=diag(0,1,2) and p=diagσ, the normalized transverse tangent e=diag(1,−2,1)/C, C²=1/p₀+4/p₁+1/p₂, has ∂_ξD(φ,0)=−φ²/(vC)+O(φ³) in the affine chart. Thus reference-point orthogonality alone does not guarantee a quadratic entropy error relative to the affine line. The Gibbs projection removes this ambiguity.

### 10.2. Adjoint formulation

For each prescribed J, let ℒ_J be a linear trace-preserving GKSL generator [R5,R6], and keep K,σ fixed. Define B_J=ℒ_J†(K). Then

$$
\dot\phi=f(\phi,J)+r_\phi,\qquad
f=\frac{\operatorname{Tr}(\rho_* B_J)}{\sqrt v},\qquad
r_\phi=\frac{\operatorname{Tr}[(\rho-\rho_*)B_J]}{\sqrt v}.
$$

The general quantum statement does not assume that individual populations evolve autonomously. If they do, B_J reduces to the diagonal vector Q_Jᵀk used below.

**Theorem 1: response certificate.** With natural logarithms,

$$
|r_\phi|\le C(J)\sqrt\Delta,\qquad
C(J)=\frac{\sqrt2}{\sqrt v}
\inf_{a_0,a_1}\|B_J-a_0I-a_1K\|_{\rm op}.
$$

To prove it, write δρ=ρ−ρ_* and use Trδρ=Tr(Kδρ)=0. Subtracting any affine-in-K observable changes no residual. Trace/operator norm duality bounds the result by ||δρ||₁||B_J−a₀I−a₁K||op/√v, and ||δρ||₁≤√(2Δ) completes the proof. Finite constants exist at fixed J in finite dimension; usefulness requires a declared operating/error budget, not merely finiteness.

**Theorem 2: exact closure.** Exact closure for every state is equivalent to B_J∈span{I,K}. Necessity follows by testing all traceless, zero-K-expectation perturbations about interior states. If B_J=a₀(J)I+a₁(J)K, the exact law is necessarily affine:

$$
\dot\phi=a_1(J)\phi+
\frac{a_0(J)+a_1(J)\mu_0}{\sqrt v}.
$$

Small operator distance from this span gives a controlled residual, not automatically a small trajectory error. Nonlinear feedback in J that depends on unretained state variables is outside the prescribed-input theorem.

### 10.3. State reconstruction, attraction and prediction error are separate

Exact observable closure does not require a small Δ. The stronger state-reconstruction claim is accepted only where Δ≤δ_tol D_red, with the ratio used when D_red>0. At scalar zeros, a specified absolute-error convention or an exact zero-state argument is needed.

For a CPTP propagator Φ_t,s that maps the retained family at s into the retained family at t, minimization and relative-entropy contraction give Δ(t)≤D(Φρ(s)‖Φρ_*(s))≤Δ(s). A strictly quantitative contraction estimate is still needed for attraction; preservation alone permits constant Δ. For fixed K and differentiable full-rank trajectories, a direct diagnostic is

$$
\dot\Delta=\operatorname{Tr}\{\mathcal L_J[\rho]
(\log\rho-\log\rho_*)\}.
$$

A moving K contributes additional reference terms and must not be substituted into that fixed-reference formula unchanged.

If φ_red solves the reduced law with the same initial scalar and input, and f is uniformly Lipschitz with constant L_f on the domain, then

$$
|\phi(t)-\phi_{\rm red}(t)|
\le\int_{t_0}^t e^{L_f(t-s)}C(J(s))\sqrt{\Delta(s)}\,ds.
$$

This is the prediction-error certificate. Scalar instability can amplify small residuals. Exact observable closure sets the integrand to zero regardless of the state-reconstruction error.

### 10.4. Final meaning of T3

The final T3 program is an observable-closure and controlled-response program: specify the generator, derive f and r, certify a state regime when that stronger interpretation is needed, and propagate residuals into prediction errors. It is not an action-emergence theorem. In particular, deterministic local relaxation can satisfy an exact reduction yet fail to be equivalent to a regular conservative one-field Euler–Lagrange system. Eliminated modes may generate memory or colored noise outside an exact observable closure. No Z_eff, V_eff or F(φ)R follows from T3.

'''

applications=old(9,16)
applications+='''### 16.7. Archived galaxy reproduction and uncertainty propagation

The broader computational record contains a recovered v3.3 objective and a 300,000-realization uncertainty study. Re-running the source optimizer in that earlier study gave MW χ²=57.3949, Draco χ²=305.1490 and total χ²=362.54387, close to the quoted joint total but not the printed per-galaxy decomposition. A separate lower-objective bounded-search candidate hit its iteration limit and was not a certified optimum. A deterministic envelope on the source box implied Draco χ²≥188.57, excluding the printed 147.81 for that objective and those bounds. This is not a statement about every capacity–expansion model.

The three 100,000-draw ensembles were prior-predictive or stress distributions, not posteriors. The fraction below the source's permissive χ²<725.08 threshold was 2.332% under broad uniform inputs, 2.653% under an analyst-selected log-scale distribution and 69.580% under local perturbations around the recovered fit. These fractions quantify conditional parameter-volume behavior, not probabilities that a physical theory is true. All draws and source snapshots are supplied. They were not regenerated for this manuscript; their original seeds, priors and uncertainty limitations remain attached to the archived report.

### 16.8. What the resonance, optical and warp comparisons add

The matched resonance comparison found identical trajectories for a proposed informational oscillator and a conventional oscillator with the same coefficients. Size, independently controlled stiffness and nonlinear-amplitude interventions distinguish selected completions only when the corresponding physical controls are independently justified. The supplied simulations do not identify a geometric origin from a 1 Hz peak.

The optical positioning archive compares 22 experimental configurations from 20 publications, preserving differences in mechanism, power basis, viewing conditions and force meaning. It is a representative comparison, not an exhaustive priority review. Its calibrated-visibility and force-budget conclusions constrain the slab proposal without claiming a universal limit on all optical architectures.

The independent warp reference audit measured spatial order approximately 2.027 and Appendix-A temporal order approximately 1.020 on its own refinement sequence, while split-damping Verlet and implicit midpoint approached order two. The interactive solver's different shorter refinement sequence gave approximately 2.109 and 1.040. These are different sequences, not inconsistent estimates of a single reported run. The long GPU calculation and moving-shift model were not reproduced, and no propulsion validation follows.

'''

agenda='''## 17. Research agenda and deferred empirical protocol

The priority is to identify the physical matter/probe/bath construction that selects the source operator, reference and rate law. The latest benchmark proves that a responsive, entropy-controlled scalar regime exists under explicit assumptions. It also shows that the inherited source direction can fail state reduction even when its observable closes exactly. The next physical derivation must explain that selection rather than stipulate alignment solely to obtain a one-coordinate result.

A gravity calculation additionally needs a covariant local state construction, the metric functional responses of the states and modular generator, the physical clock/matter metric, and the stress-energy and conservation of the complete source/bath sector. The independent-scalar Yukawa branch cannot simply be inherited from the response theorem. A bath-relaxation rate is not a Lorentzian particle mass, and an imposed thermal reference is not automatically a gravitational vacuum.

The QSTF empirical protocol remains deferred rather than displaced by invented results. Its unfinished requirements are retained below as a separate gated research track.

'''+parts[next(k for k in parts if k.startswith('10. '))]

repro='''## 18. Reproducibility and coverage

The companion archive contains the current manuscript, preserved earlier reports, available research source code, notebooks, test suites, application numerical/front-end source, public/development data snapshots and the historical software archives. Workspace-relative paths are retained so the recent verifier entry points run from the archive root. The original ODIM-U gravity PDF is included at its expected source path solely for the provenance check. Other uploaded raw collections, private workspace content and reserved cohort measurement bodies are not bundled.

The five recent verifiers contain 31 gravity, 40 thermal, 28 T2, 33 fixed-rate many-state and 30 source-dependent checks. These are separate component records, not independent evidence units or a pooled physical-validation score. The final archive also carries the historical 44-check cross-paper record, 40-test shared core, 56-test CMS package, 20-check bridge record, 76-test QSTF workflow and 18 cohort-record checks. A passing counterexample check verifies a negative conclusion.

All ten selected commands completed successfully in the fresh isolated rerun. Their exact commands, component check counts, exit statuses and logs are recorded in `reproduction_report.json`. Those runs use a temporary extracted copy to preserve the historical records in the workspace. The large galaxy stress ensembles, all legacy application simulations and the original long GPU calculation are not silently claimed to have been rerun. The archive integrity manifest hashes every payload member before execution; scientific verifiers may intentionally rewrite their result JSON files in a reproduced copy.

The original papers and long sources retain their recorded coverage limitations. Some bibliographic/priority and source-data provenance questions are unfinished. No author declaration is supplied by this draft, and no new public deposit or DOI is created. Full code means the available research code and notebooks, not third-party installed packages or the Co-scientist hosting service. Three historical app directories contain only dependency records in the current workspace; their missing UI sources are not reconstructed or represented as recovered. The available warp numerical solver is standalone, while its front end still relies on the host components noted in the archive guide.

'''

discussion='''## 19. Discussion

The program's coherent mathematical core is now more specific than a shared vocabulary. A declared observation channel supplies statistical distinguishability. A full-rank reference and a chosen modular observable supply a signed informational coordinate. A Gibbs information projection separates the entropy represented by that coordinate from the discarded state information. A specified generator then decides whether the observable closes and whether the full state remains approximately represented by it. These are distinct assertions with different proofs.

The original-action checkpoint advances the gravitational calculation without solving the information-to-gravity problem. It derives bulk terms and source-normalized weak-field potentials under an independent-scalar assumption. The equal-state quadratic obstruction explains why the original entropy identification cannot simply inherit that linear branch. The signed coordinate avoids the cusp and perturbation-order problem but changes what is being assumed about the gravitational field. T3 deliberately does not fill that variational gap by relabeling a response equation as an action.

The strongest recent positive result is a nontrivial many-state regime with nonzero source susceptibility, exact observable closure and a continuous-time entropy certificate. The source-dependent reset family also produces a decisive limitation: weak forcing by itself does not enforce scalar state reduction. The inherited source operator points mostly outside the selected modular-energy direction in the reference Fisher geometry. Choosing an energy-aligned source supplies a controlled example, but the alignment remains a constitutive input. This is a testable physical selection problem, not an argument that all information-based physical models fail or succeed together.

The earlier application audits remain important because they prevent an internal consistency result from being mistaken for a new observation. Reproducing a headline galaxy objective does not reproduce a different printed model; an assumed oscillator frequency does not establish its origin; a convergent scalar field solver does not validate a prescribed superluminal trajectory; and deterministic timing statistics do not become measured proper time through their units. The full code and negative results are retained so these distinctions can be checked rather than accepted rhetorically.

A single unified presentation is therefore possible without claiming a unified, validated physical mechanism. Its present value is a map of mathematical implications, explicit constitutive choices and empirical obligations. The next physical advance must add a source/reference mechanism, a controlled metric coupling or a genuinely discriminating observation—not merely expand the application list.

'''
conclusion='''## 20. Conclusion

This full working draft consolidates the ODIM/ODIM-U, QSTF, Foundry and Hillbilly Frontier program from its source audits through source-dependent many-state response. It records completed mathematical repairs and executable checks alongside the claims that failed and the physical identifications that remain unresolved.

The new informational result is an observable-closure theorem with a geometric entropy certificate and explicit prediction-error control. Source-dependent thermal rates can make the modular-energy coordinate responsive while retaining exact closure. A declared aligned weak-source regime has a uniform relative-state-error bound, whereas the inherited unaligned coupling fails that stronger interpretation even for weak static forcing.

The original gravitational action has a checked conditional weak-field branch, but no proof yet identifies the reduced response coordinate with a physical spacetime field possessing the required action and matter coupling. No new gravity, superconductivity, propulsion or confirmatory pulsar result is claimed. The accompanying archive preserves available source code, historical evidence, reproducibility instructions and the uninspected-cohort boundary for the next stage of work.

'''

appendix='''## Appendix A. Complete archive and execution map

The archive root preserves `co-scientist-outputs/` and the available `apps/` source paths. The new manuscript is in `paper/`; the archive README explains dependencies, integrity verification and rerun groups. `MANIFEST.json` records path, byte count and SHA-256 for payload files. `reproduction_report.json` records the fresh isolated reruns. Original per-module results are preserved as evidence, with their original dates and scientific limits.

| Component | Primary entry point or record |
|---|---|
| Original nonminimal gravity sector | `co-scientist-outputs/gravity-derivation-v1/verify_gravity.py` |
| Exact thermal C1 system | `co-scientist-outputs/thermal-closure-c1-v1/verify_thermal_closure.py` |
| T2 bounds and counterexamples | `co-scientist-outputs/reduction-t2-v1/verify_reduction.py` |
| Fixed-rate many-state classification | `co-scientist-outputs/many-state-gksl-t3-v1/verify_many_state.py` |
| Source-dependent responsive benchmark | `co-scientist-outputs/source-dependent-gksl-t3-v1/verify_source_dependent.py` |
| Frozen supported QSTF code | `co-scientist-outputs/qstf-workflow-v2/software/qstf_cli.py self-test` |
| Shared cross-domain repair core | `co-scientist-outputs/unified-research-audit/repair_bundle/test_repair_core.py` |
| CMS repair | `co-scientist-outputs/odim-full-audit/repair_package/test_odim_fixed.py` |
| Cohort record verifier, not outcome analysis | `co-scientist-outputs/qstf-confirmatory-cohort-v1/scripts/verify_record.py` |
| Galaxy uncertainty source and all draws | `co-scientist-outputs/hillbilly-uncertainty/` |
| Warp solver and available UI source | `apps/refineYourWarpBubbleModel/` |

The ZIP is the requested full available research-code bundle, not a blanket relicense. Dataset and third-party notices remain applicable. The 26 reserved measurement bodies are excluded; access declarations remain unsigned. No automatic command is supplied that unblinds those bodies or runs a confirmatory forecast.

'''
refs=parts['References']
refs=refs.replace('### Primary dataset identifiers','''**[R5]** Lindblad, G. (1976). *On the generators of quantum dynamical semigroups*. https://doi.org/10.1007/BF01608499. Title, author, year and DOI checked against OpenAlex for this draft.

**[R6]** Gorini, V., Kossakowski, A., and Sudarshan, E. C. G. (1976). *Completely positive dynamical semigroups of N-level systems*. https://doi.org/10.1063/1.522979. Title, authors, year and DOI checked against OpenAlex for this draft.

### Primary dataset identifiers''')
contents=[header,intro,old(2,2),old(3,3),old(4,4),spacetime,
 module('co-scientist-outputs/gravity-derivation-v1/gravity_derivation.md',6,'Original-action gravity: bulk equations and the conditional source-normalized branch'),signed,
 module('co-scientist-outputs/thermal-closure-c1-v1/thermal_closure.md',8,'Exact two-level thermal reference and conditional excitation'),
 module('co-scientist-outputs/reduction-t2-v1/reduction_theorem.md',9,'Controlled transverse reduction and its limitations',replace=[('T3','the action-emergence proposal')]),observable,
 module('co-scientist-outputs/many-state-gksl-t3-v1/many_state_gksl.md',11,'Fixed-rate many-state GKSL control and its source-blindness',replace=[('not yet adopted','subsequently tested in Section 12'),('not yet adopted','subsequently tested'),('not-yet-adopted','subsequently tested'),('Minimal candidate correction for source excitation—not yet adopted','Source-dependent continuation')]),
 module('co-scientist-outputs/source-dependent-gksl-t3-v1/source_dependent_t3.md',12,'Source-dependent thermal rates: responsive closure and an all-history certificate'),
 old(6,13),old(7,14),old(8,15),applications,agenda,repro,discussion,conclusion,
 '## Author contributions, AI assistance and declarations\n\n'+parts['Author contributions, AI assistance and declarations'],
 '## Acknowledgments\n\n'+parts['Acknowledgments'],appendix,
 '## Appendix B. Additional short derivations\n\n'+parts['Appendix B. Short derivations and restrictions'],
 '## References\n\n'+refs]
text='\n\n'.join(contents)
text=text.replace('The full original nonminimal action remains unvaried.','The full joint state/metric/reference variation remains incomplete.')
# Keep all historical checkpoint records in the bundle, but not first-person chat phrasing.
text=text.replace("at the user's request","as the selected benchmark").replace('User-selected','Selected').replace('at this checkpoint','at the stated checkpoint')
text=text.replace(r'\quad\text{for all }m,n.',r'\quad(m,n=0,\ldots,N-1).').replace('a author-approved','an author-approved').replace('not yet the requested source-derived information-to-gravity result','not a source-derived information-to-gravity result').replace('**Bottom line:**','**Summary:**')
# Normalize legacy TeX font switches into Pandoc-compatible math commands.
text=re.sub(r'\\rm\s+([A-Za-z]+)',lambda m:r'\mathrm{'+m[1]+'}',text)
# Equivalent component formulas avoid optional matrix-layout markup in Word.
text=text.replace(r'\rho=\begin{pmatrix}1-q&c\\c^*&q\end{pmatrix},\qquad',r'\rho_{00}=1-q,\quad\rho_{11}=q,\quad\rho_{01}=\overline{\rho_{10}}=c,\qquad')
text=re.sub(r'L_\{ij\}=\\begin\{cases\}.*?\\end\{cases\}',lambda m:r'L_{ii}=1/r_i,\qquad L_{ij}=\frac{\log r_i-\log r_j}{r_i-r_j}\quad(r_i\ne r_j)',text,flags=re.S)
(P/'full_paper.md').write_text(text)
print(json.dumps({'words':len(re.findall(r'\S+',text)),'characters':len(text),'display_math_blocks':text.count('$$')//2}))
