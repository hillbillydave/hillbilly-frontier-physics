"""Restore audited losses and integrate the supplied T3–T8 specification into frozen v4.2."""
from pathlib import Path
import re,json,csv,hashlib,difflib,subprocess
from formal_sections import audit,FIELDS
P=Path(__file__).resolve().parent.parent;BASE=P.parent/'full-program-paper-2026-11-19-v4.2/full_paper.md';old=BASE.read_text();text=old
EXPECTED='64fb415b84eb4e6e7e0412a60339c238a05b9497501c6a19dd1f6a40439d79fe'
assert hashlib.sha256(old.encode()).hexdigest()==EXPECTED
subprocess.run(['python3',str(P/'scripts/verify_restoration.py')],check=True,stdout=subprocess.DEVNULL)
R=json.loads((P/'restoration_checks.json').read_text());b=R['benchmark']
def once(a,c):
 global text
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,c,1)
def append(prefix,body):
 global text
 hs=list(re.finditer(r'^(#{1,4}) ([^\n]+)\n',text,re.M));hit=[i for i,h in enumerate(hs) if h[2].startswith(prefix)];assert len(hit)==1,(prefix,hit)
 i=hit[0];end=hs[i+1].start() if i+1<len(hs) else len(text);text=text[:end]+body.strip()+'\n\n'+text[end:]
def contract(status='Scoped mathematical/documentary addition; no physical completion.'):
 vals=['The fixed-reference/full-rank, model, history or documentary hypotheses explicitly stated below.','Restored identities, residual types and fully specified synthetic checks.','Only the local identity, inequality or record is asserted; parent physical and empirical gates are unchanged.','The displayed derivation, named fixture and edition-local verification script.','Reproduce each component within its hypotheses and keep every unfulfilled gate explicit.','A within-domain counterexample refutes a component; unverified supplied numbers or physical extrapolation do not establish it.',status]
 return ' '.join('**'+k+'.** '+v for k,v in zip(FIELDS,vals))+'\n\n'
once('Version 4.2 · 19 November 2026','Version 4.3 · 19 November 2026')
for a,c in [('No new full ZIP is produced for v4.2.','No new full ZIP is produced for v4.3.'),('including the present v4.2 edition','including the present v4.3 edition'),('this version 4.2 monograph','this version 4.3 monograph')]:
 if a in text:once(a,c)
once('Physical alignment, informational gravity, propulsion and observational confirmation are not established.','This edition restores two explicitly omitted many-state mathematical details and earlier interface expressions, distinguishes dynamical closure residuals from general observable reconstruction errors, and adds a finite-memory estimate and reproducible synthetic specification checks. Physical alignment, informational gravity, propulsion and observational confirmation are not established.')
append('2.2.',r'''
**Restored uncertainty interface (earlier synthesis Eq. B5).** For a declared differentiable feature map F:U↦X, input covariance Σ_U and linearization point, first-order propagation gives

$$
\Sigma_F\simeq J_F\Sigma_UJ_F^T,\qquad
\operatorname{Var}(\ell)\simeq(\nabla_U\ell)^T\Sigma_U\nabla_U\ell.
$$

These are small-uncertainty linearization approximations, not exact finite-error identities. Correlations belong in Σ_U; a chosen feature weighting is not automatically a likelihood-derived information matrix. This statistical covariance is distinct from the quantum observable covariance in Chapters 9–12.
''')
append('2.3.',r'''
**Restored optional interface (historical, inactive for confirmation).** The earlier synthesis also wrote the complete substitution

$$
T_{Q,\mathrm{geo}}=\int_{\mathcal I}
\frac{S_{\mathrm{ref}}}{\max(S_{\mathrm{geo}}(t),\epsilon)}
B\!\left(\max(S_{\mathrm{geo}}(t),\epsilon)\right)dt,
\qquad S_{\mathrm{geo}}(t)=t_*\psi(d_O(t)).
$$

It requires its own time scale, map, nonnegative statistic, positive floor and calibration. This is an optional composed functional, not an identification with measured residuals or proper time. It is not an additional active pulsar endpoint: Chapter 22 retains exactly the existing variance-only draft.
''')
append('6.2.',r'''
**Restored three-level affine-chart obstruction (v2.0–v2.3 §10.1).** Let K=diag(0,1,2), σ=diag p=e^(−K)/Tr(e^(−K)), μ=Σp_i k_i and v=Σp_i(k_i−μ)². Define n_i=p_i(k_i−μ)/√v and

$$
e=\operatorname{diag}(1,-2,1)/C,\qquad C^2=1/p_0+4/p_1+1/p_2.
$$

On the local positive affine chart ρ=diag p+φ diag n+ξe, trace and mean constraints give Tr e=Tr(Ke)=0, and Σe_i n_i/p_i=0. Nevertheless,

$$
\left.\partial_\xi D(\rho\Vert\sigma)\right|_{\xi=0}
=-\frac{\phi^2}{vC}+O(\phi^3).
$$

**Derivation.** The derivative is Σe_i log(1+φ n_i/p_i). Its linear coefficient vanishes by orthogonality. Its quadratic coefficient is −Σe_i(k_i−μ)²/(2v)=−1/(vC), since the second finite difference of (k−μ)² at k=0,1,2 is two. Positivity restricts this Taylor expansion to a neighborhood of the full-rank reference. Thus reference-point orthogonality does not make the affine line a finite-displacement entropy minimizer; the Gibbs projection, not that line, supplies the exact entropy split.
''')
append('6.7.',r'''
**Restored fixed-reference gap derivative (v2.0–v2.3 §10.3).** For a differentiable full-rank trajectory and its interior Gibbs projection, with K and σ fixed,

$$
\boxed{\dot\Delta=\operatorname{Tr}\{\mathcal L_J[\rho](\log\rho-\log\rho_*)\}.}
$$

**Proof.** Differentiate Δ=D(ρ‖σ)−D(ρ_*‖σ). Unit trace removes the identity derivative. Since logρ_*−logσ=aI+λK and Tr(Kρ̇_*)=Tr(Kρ̇), the derivative of the reduced entropy equals Tr[ρ̇(logρ_*−logσ)]. Subtraction gives the displayed identity. On absolutely continuous trajectories it holds almost everywhere where these derivatives exist. It fixes no sign without extra hypotheses; moving reference/K protocols require their own terms.
''')
append('6.8.',r'''
**Formal closure and inversion specification.** Use the adjoint-span criterion in §6.5 for continuous-time closure. For the discrete reset map E_p(ρ)=(1−p)ρ+pσ, 0≤p≤1,

$$
\mathcal E_p^\dagger(K)=(1-p)K+p\mu_0I,
\qquad \phi_{n+1}=(1-p)\phi_n.
$$

A continuous-time realization L=γ(E_p−id), γ≥0, has L†(K)=−γp(K−μ_0I); hence r_φ=0 for every allowed state, coherent or diagonal. The reset mixture is CPTP even without a commutation restriction on the input state. A fixed σ independent of J does not itself produce J-susceptibility. For a separately specified commuting driven target σ_J∝exp(−K+qJM),

$$
\left.\partial_J\frac{\operatorname{Tr}(\sigma_JK)-\mu_0}{\sqrt v}\right|_{J=0}
=\frac{q\operatorname{Cov}_\sigma(K,M)}{\sqrt v}.
$$

Ordinary covariance in this formula uses the commuting domain; noncommuting exponential perturbations require their appropriate integral response form. The target change and rate law must be supplied rather than inferred from closure.

**Residuals must not be conflated.** For any Hermitian readout M, define its contrast relative to σ and its static reconstruction error by

$$
\delta\langle M\rangle=\operatorname{Tr}[(\rho-\sigma)M]
=\operatorname{Tr}[(\rho_*-\sigma)M]+r_M,
\qquad r_M=\operatorname{Tr}[(\rho-\rho_*)M].
$$

The same trace constraints and Pinsker argument yield

$$
|r_M|\le C_M\sqrt\Delta,\qquad
C_M=\sqrt2\inf_{a,b\in\mathbb R}\|M-aI-bK\|_{\mathrm{op}}.
$$

Only for M=B_J/√v is this the dynamical r_φ and C(J) of §§6.3–6.4. A nonzero generic r_M is compatible with identically zero reset r_φ. A numerical supremum on a sampled grid is not a sharp global constant or a maximal certified inversion domain. The one-sided aligned Gibbs-segment certificate, scalar-zero cancellation obstruction and nonnormal-transient warning remain as stated in Chapters 5 and 7. Appendix N records the supplied numerical claims separately from a fully specified fixture.
''')
append('12.1.',r'''
**Interaction-derived candidates (T4A–T4B).** In a specified microscopic model write H_int=Σ_α S_α⊗B_α and derive candidate system source operators from these interaction channels, together with the preparation, bath state/correlations and observed probe coupling. This identifies candidates, not yet the physical effective source M: channel mixing, elimination, reference choice and the typed embedding must still be derived or declared with error budgets. A hand-chosen aligned S_α is a control rather than evidence of source selection. A few-level or harmonic system with a structured bosonic/spin bath is an admissible model class to specify, not a derivation supplied by naming that class.
''')
append('12.3.',r'''
**Mandatory raw-variance retention audit.** For the covariance-orthogonal projection P in the centered observable quotient, report

$$
f_{\mathrm{ret}}=\frac{\operatorname{Var}_\sigma(PM)}{\operatorname{Var}_\sigma(M)},
\qquad f_{\mathrm{disc}}=1-f_{\mathrm{ret}},
$$

together with raw and projected alignment, the projection definition, and the unprojected denominator. For a one-dimensional covariance-unit direction v_0, f_ret=cos²(M_c,v_0) only when the cosine uses that same covariance inner product. A reported cosine 0.2206 would imply f_ret=0.04866436≈4.87%, not near-complete retention. This is observable variance, not thermodynamic energy without a separate identification. A Frobenius/Euclidean cosine cannot silently be substituted for the covariance cosine.

A candidate must receive a low-retention flag when f_ret<τ_ret under a justified, pre-outcome threshold. Here τ_ret is REQUIRED — UNSET; without an approved threshold the retention gate is not certified, rather than assumed to pass. No physical source operator, projection metric or truncation is specified by the cosine alone. Exact r_KM²=(1+η)^(−1) remains a covariance-geometric identity, whereas identifying η with the limiting entropy quotient retains the commuting weak-static hypotheses of Chapter 9 and excludes zero alignment/variance degeneracies.
''')
append('13.1.',r'''
**Expansion control (T5A).** Before making a perturbative/local approximation, declare dimensionless small parameters, the rescaled units, observation interval, history/state class and target error norm. Weak coupling means a dimensionless coupling relative to specified system/bath scales, not an unqualified numerical g; memory expansion may use ε_mem=ω_hist/γ_B or τ_bath/τ_sys. An exact finite Gaussian elimination, such as the component above, needs no artificial weak-coupling expansion, but any subsequent local/noise/truncation approximation still needs its own parameter and remainder. This does not identify the system coordinate with the informational scalar or derive a general action.
''')
append('14.2.',r'''
**Additional exponential-memory estimate (T5B component).** In declared model units take C(u)=g²e^(−γ_B u), γ_B>0, and an absolutely continuous history with |ẋ|≤L_x on [0,t]. For

$$
R(t)=\int_0^t C(u)[x(t-u)-x(t)]du,
$$

the integral form of the mean-value bound gives

$$
|R(t)|\le g^2L_x\int_0^t ue^{-\gamma_Bu}du
=\frac{g^2L_x}{\gamma_B^2}[1-(1+\gamma_Bt)e^{-\gamma_Bt}]
\le\frac{g^2L_x}{\gamma_B^2}.
$$

For g=0.25, γ_B=5 and x(t)=sin(0.5t), L_x=0.5 and ε_mem=0.1. Independent quadrature gives |R(10)|=2.3238831435×10⁻⁴, below 1.25×10⁻³. These are dimensionless/model-unit values, not physical error bars.

The approximation here uses the finite-time coefficient ∫₀ᵗC(u)du. Replacing that coefficient by its infinite-time value adds the initial-layer discrepancy (g²/γ_B)e^(−γ_Bt)|x(t)|. The kernel need not be a derived microscopic bath correlation merely because its shape is exponential. A required tolerance remains to be chosen before applying the bound; this calculation alone does not control quantum noise, state error, positivity, secular error or gravitational dynamics.
''')
append('15.1.',r'''
**T6A dependency requirement.** Vary every actual metric dependence of ρ, σ and K, including K=−logσ up to the declared normalization convention, transport, traces, pairings and regulator/boundary terms. If σ or K depends on g_μν, it cannot be held fixed while calling the result a total metric variation. A genuinely metric-independent prescribed reference is a legitimate restricted model only when that protocol is explicitly stated; it is not the general jointly coupled theory.
''')
append('16.1.',r'''
**T6B acceptance requirement.** A closed candidate must demonstrate preservation of its normalization/modular/positivity conditions and any Hamiltonian, diffeomorphism or conservation constraints under the actual truncated evolution. Naming the constraints or citing a conditional on-shell identity for an unspecified action does not establish propagation. Explicit boundary data and a truncation-error audit are required.
''')
append('17.2.',r'''
**T6C acceptance requirement.** Select a deterministic physical reference update, a justified stochastic/conditional protocol with its conditioning record, or an exact symmetry that specifies σ and K along the trajectory. State the initial reference and the modular dependence. Deterministic evolution is one option, not a reason to exclude a fully specified conditional reference law. Reference choice must not be retuned using the target outcome to improve alignment. No such physical reference dynamics is completed here.
''')
append('18.1.',r'''
**T7A routing rule.** Statistical/Fisher metrics and physical spacetime geometry remain different objects. Terms may enter a proposed metric equation as physical source/stress contributions only through an explicitly stated action or matching rule; describing them as derived from the informational framework additionally requires the T4–T6 chain. Conditional action variations remain useful records without satisfying that chain.
''')
append('19.1.',r'''
**T7B limit requirement.** Derive a regime recovering the appropriate Newtonian and GR equations and solutions with specified energy/length scales, matter normalization, gauge/boundary conditions and quantified extra-mode corrections. A weak-field approximation is not by itself a low-energy decoupling proof. State which coefficients are calculated and which remain fitted inputs. Appendix C is still a conditional branch, not the missing informational matching derivation.
''')
append('20.1.',r'''
**T7C quarantine and comparison rule.** Any proposed signature must name an observable and a matched standard baseline with nuisance/error treatment. Scalar-tensor, Yukawa, radial-profile and exploratory warp/material calculations remain conditional or exploratory unless their physical derivation and calibration are separately established. T4–T6 completion is necessary to claim the particular informational route, not a claim that all other gravity research awaits this framework. Informational gravity and warp propulsion remain unestablished; a well-controlled zero departure remains an admissible result.
''')
append('22.2.',r'''
**Eligibility/freeze implementation requirements (T8A–T8B).** Explicitly lock inclusion/exclusion, minimum cadence/span, outlier/glitch treatment, timing/noise fit, dependence handling, all hyperparameters and significance/effect-size/multiplicity policies before evaluation. The 13-source/26-file SHA-256 reservation is an identity ledger, not an eligible/blinded cohort by itself. The required investigator declarations and scientific thresholds remain unset. Raw-file checksums already in that ledger may be included in an immutable freeze without reopening reserved measurement bodies. A local hash or this manuscript is not an external registration.
''')
append('22.4.',r'''
**Training-normalized variance reporting.** Once a strictly pre-origin, positive training variance V_train is specified and frozen, Q_obs/V_train can be reported as a dimensionless descriptive normalization of the same future-block variance. It is not a newly selected confirmatory score here: the frozen quadratic primary score and gated secondary rule remain in §22.5. Choosing pre-whitening, a different divisor, filtering or a different baseline would change the estimand/protocol and must be resolved before freeze, not treated as an interchangeable post-hoc option. Appendix N's independent-normal mock uses divisor n in both blocks and is not a model of pulsar noise.
''')
append('23.',r'''
**T8C release requirement.** Before an eligible held-out execution, publish the approved canonical plan and immutable code/configuration/environment manifest with the existing input identities and external timestamp/digest. Then run the declared held-out block without threshold tuning and report deviations under the registered policy. Synthetic rehearsal is permitted only as an explicitly separate mock; it neither unblinds the cohort nor fills the physical proxy bridge. No external freeze or held-out execution is performed by this edition.
''')
append('24.',r'''
**T8D replication package requirement.** A future release should include pinned environment/dependency versions, deterministic seeds where applicable, preprocessing/analysis entry points and SHA-256 verification manifests sufficient to regenerate its tables/figures from legally available inputs without manual changes. Restricted data require a truthful access procedure rather than a false self-contained-raw-data claim. Software reproduction of the same inputs is not independent empirical replication; the latter needs the prespecified independent data/analysis and overlap accounting. No package for a completed confirmatory study exists merely because this monograph can be rebuilt.
''')
append('G.3.',r'''
**Restored continuous-time matrix form.** The fixed-source semidiscrete construction preceding the implicit step is

$$
M\dot f=-Hf+b,\qquad H=\kappa_fK+(\lambda+\beta)M.
$$

Here M is the positive shell mass matrix, K the symmetric stiffness matrix, and b includes the declared source/boundary terms; these local matrix symbols are unrelated to the source observable M of Chapters 8–12. Time dependence of b adds work and changes the fixed-source energy accounting.
''')
append('G.4.',r'''
**Restored full host display (earlier synthesis Eq. B7).** With the same declared model units and fixed-background convention,

$$
V_r=\frac\lambda2(f-1)^2+\frac\beta2(f-O)^2+\frac\eta2(E-1)^2,
$$

$$
S_r=\int d^4x\sqrt{-g}\left[-\frac{\kappa_f}{2}g^{\mu\nu}\partial_\mu f\partial_\nu f
-\frac{\kappa_E}{2}g^{\mu\nu}\partial_\mu E\partial_\nu E-V_r\right].
$$

Its fixed-background Lorentzian field equations remain second order, not the chosen dissipative gradient flow. The preceding static reduction and lapse/source restrictions continue to apply. Reprinting the action does not derive a gravity coupling.
''')
append('K.1.',r'''
**Restored optional calibration family (earlier synthesis Eq. B6).** One may instead postulate

$$
f=\Pi_O/E>0,\qquad N_O^2=\mathcal N_O(f),\qquad
\mathcal N_O:(0,\infty)\to(0,\infty),\quad
\mathcal N_O(1)=1,\quad\mathcal N'_O>0.
$$

The identity map remains the working choice used in the preceding discussion. The wider family is an inactive constitutive alternative requiring independent calibration, not an extra derived degree of gravitational prediction. No existing gravity calculation is reinterpreted as having tested all such maps.
''')
# Recover the old map verbatim, explicitly as a historical record.
ledger=P.parent/'v1-to-v4.2-completeness-audit/content_ledger.csv'
with ledger.open(newline='') as f:artifact=next(r['source_text'] for r in csv.DictReader(f) if r['unit_id']=='U0248')
app='## Appendix N. Restored history and scoped T3–T8 specification checks\n\n'+contract('Documentary restoration and synthetic component checks; not physical or empirical confirmation.')
app+='### N.1. Repair scope and historical artifact map\n\n'+contract()+'This v4.3 edition restores the two confirmed main-line omissions identified by the v1-to-v4.2 audit, the covariance interface and the explicit optional/condensed expressions catalogued there. It also reprints the v1.0 Appendix A artifact table below. Paths and statuses in this table are historical documentary records under `co-scientist-outputs/`, not a replacement for the current execution map in J.3. No target of these paths was opened for measurement analysis by this revision.\n\n'+artifact+'\n\nThe earlier audit still contains unresolved antecedent prose differences. Restoring its confirmed items does not certify every sentence in every historical edition as semantically retained. Superseded authorship, invalid claims, stale diagnostics and the inactive older pulsar endpoint are not reinstated.\n\n'
app+='### N.2. Supplied figures versus independently specified checks\n\n'+contract()+'''The supplied T3–T8 specification is incorporated with the distinctions in Chapters 6 and 12–24. The values below keep their actual provenance rather than being relabeled as reproduced evidence.

| Supplied quantity | Disposition |
|---|---|
| Three-level entropy-split error approximately 8.84×10⁻¹⁴ | Not independently reproduced: β and energies alone do not specify source operator, state grid, projection implementation or tolerances. A separately specified check follows. |
| Residual supremum approximately 0.1411 | Not independently reproduced: readout/generator/grid and residual definition missing. It cannot be the nonzero dynamical residual of an exactly closing reset channel. |
| cos(M_c,v_0)≈0.2206 and share≈4.87% | Squaring gives 0.04866436. Actual operator/projection and metric are unspecified; only the arithmetic is checked. |
| Exponential memory | Independently reproduced as 2.3238831435×10⁻⁴, below 1.25×10⁻³, within the stated model-unit history class. |
| 13-source mock mean ratios approximately 0.81 and 1.24 | Not independently reproduced: no seed, exact shifted subset or full estimator specification supplied. These may be individual mock realizations, not stationary-null expectations. |

'''
app+='### N.3. Fully specified three-level and variance fixtures\n\n'+contract()
app+=r'''**Three-level fixture.** Use K=1.2 diag(0,0.8,1.9), σ=exp(−K)/Z, M=diag(1,−0.4,0.7), σ_J∝exp(−K+JM), J=0.1,0.15,…,0.7, and ρ=(1−a)σ+aσ_J for a=0,0.025,…,1. The 533 states are Gibbs-segment mixtures, not generally points on the one-parameter Gibbs curve. Projection matches Tr(ρK), solving its strictly monotone scalar equation. The static M error and dynamic reset error use different definitions as in §6.8; the reset generator is L=0.8(E_0.35−id).

'''
app+=f'''| Reproduced quantity | Value |
|---|---:|
| Maximum absolute entropy-split discrepancy | {b['max_entropy_split_error']:.8g} |
| Sampled max |r_M|/√Δ, with Δ>10⁻¹² | {b['max_static_M_residual_over_sqrt_gap']:.9f} |
| Operator-norm static bound C_M | {b['static_M_bound']:.9f} |
| Maximum dynamic reset |r_φ| (roundoff; exact value zero) | {b['max_dynamic_reset_residual']:.8g} |

'''.replace('Sampled max |r_M|/√Δ','Sampled max absolute r_M / √Δ').replace('Maximum dynamic reset |r_φ|','Maximum absolute dynamic reset r_φ')
app+='''The sampled maximum is not a proven supremum on all states. The linear-program bound subtracts the best affine-in-K diagonal observable in operator norm, not a fitted physical source. A numerical check supplements the analytical proofs; it does not prove a sharp domain.

**Variance rehearsal.** Use NumPy default_rng with seed 20261119; draw a 13×80 independent standard-normal training array followed by a 13×40 future array. Form paired null/shift cases from the same arrays, multiplying future rows 1–6 by 1.45 only in the shift case. Use unweighted variance with divisor n in each block. There is no pulsar timing fit, cadence, common/red noise, physical source or forecasting bridge in this fixture.

'''
app+=f'''| Mock quantity | Value |
|---|---:|
| Seeded stationary-case mean future/train variance ratio | {b['synthetic_null_mean_ratio']:.9f} |
| Seeded six-shift case mean ratio | {b['synthetic_shift_mean_ratio']:.9f} |
| Independent-normal expected stationary ratio | {b['iid_expected_null_ratio']:.9f} |
| Independent-normal expected six-shift mean ratio | {b['iid_expected_shift_ratio']:.9f} |

'''
app+=r'''For independent normal blocks with the specified divisor, E[V_future/V_train]=[(40−1)/40]·[80/(80−3)]=1.012987…, not 0.81. Multiplying six future standard deviations by 1.45 gives the mean expectation [(7+6·1.45²)/13] times this value. Finite samples vary; this does not show the supplied realization impossible. No number from this rehearsal is a physical forecast, significance gate or chosen eligibility threshold.

'''
app+='### N.4. Reproduction and unchanged gates\n\n'+contract()+f'''The edition-local `scripts/verify_restoration.py` runs {R['checks_passed']} deterministic numerical/component checks and writes `restoration_checks.json`. These include restored derivative/Taylor coefficients, reset closure, static residual bounds, the memory integral and paired variance scaling. They do not certify physical source selection, general action emergence, joint metric dynamics, a Newtonian/GR matching limit, eligible blinding or empirical replication. The old 32 theorem, 24 source-map and 61 reconciliation checks remain separate suites, with their historical scopes unchanged. No new observational run, public registration or full research/code ZIP is produced. The stand-alone pulsar template is bit-identical to v4.2; the manuscript adds explanatory implementation requirements without filling any of its required values.\n\n'''
once('## References',app+'## References')
# Documentary log is in J, not a newly claimed scientific result.
append('J.8.','**v4.3 follow-on.** Appendix N records the completeness repairs and supplied-specification review. Its 22 new checks are separate synthetic/component checks; no empirical or physical completion is added.')
coverage=audit(text);assert coverage['all_sections_have_seven_fields'],coverage
# Every earlier display and seven-field contract is retained, bibliography unchanged.
oldmath=re.findall(r'\$\$(.*?)\$\$',old,re.S);newmath=re.findall(r'\$\$(.*?)\$\$',text,re.S);it=iter(newmath)
assert all(any(c==block for c in it) for block in oldmath)
assert all(c in text for c in re.findall(r'^\*\*Assumptions\.\*\*[^\n]+',old,re.M))
refs=lambda s:re.findall(r'^\*\*\[(?:R|D|W)\d+\]\*\*[^\n]*',s,re.M)
assert refs(old)==refs(text)
assert (P/'pulsar_preregistration_template.md').read_bytes()==(BASE.parent/'pulsar_preregistration_template.md').read_bytes()
assert re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26)))
assert artifact in text and '-\\frac{\\phi^2}{vC}' in text and '\\dot\\Delta=' in text
(P/'full_paper.md').write_text(text)
(P/'section_contract_checks.json').write_text(json.dumps(coverage,indent=2)+'\n')
record=dict(revision='4.3',base_manuscript_sha256=EXPECTED,revised_manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),all_prior_display_equations_preserved=True,prior_display_count=len(oldmath),new_display_count=len(newmath),all_prior_scope_contracts_preserved=True,reference_entries_unchanged=True,main_chapters=25,parts=7,appendices=14,section_contract_count=coverage['sections_checked'],all_sections_have_seven_fields=True,both_confirmed_main_line_omissions_restored=True,antecedent_interfaces_and_historical_artifact_map_restored=True,antecedent_prose_losslessness_certified=False,preregistration_template_bit_identical=True,protocol_registered=False,cohort_accessed=False,empirical_test_performed=False,full_research_code_zip_created=False,LaTeX_compiled=False)
def numbered(s):
 found={}
 for label in re.finditer(r'^\((\d+)\)$',s,re.M):
  display=list(re.finditer(r'\$\$(.*?)\$\$',s[:label.start()],re.S))[-1];found[label[1]]=display[1].strip()
 return found
assert numbered(old)==numbered(text) and len(numbered(text))==32
record['original_numbered_equations_preserved']=32
(P/'revision_checks.json').write_text(json.dumps(record,indent=2)+'\n')
(P/'revision_v4.3.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='v4.2/full_paper.md',tofile='v4.3/full_paper.md')))
assert hashlib.sha256(BASE.read_bytes()).hexdigest()==EXPECTED
print(json.dumps(record,indent=2))
