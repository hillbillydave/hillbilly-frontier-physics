### 25.5. Framework Consolidation and Frontier Closure Program

[[CONTRACT:Open Theorem Program]]

**Purpose.** Eliminate unrecorded assumptions, undefined freedoms, undocumented tuning and untracked implementation choices throughout the Hillbilly Frontier Physics Framework. This is a development requirement, not a declaration that every latent assumption has already been discovered or that the open programs are now solved. Reference selection and physical source construction are the dominant unresolved problems.

Every identified scientific obligation receives a primary classification from the six categories below, an identifier, its domain, dependencies, evidence and success/failure criteria. A composite item must be split when its parts have different statuses. A proof is not inferred from a category, and promotion requires the corresponding evidence. Known unfilled choices remain explicitly REQUIRED — UNSET. A newly found issue must be added rather than treated as implicitly resolved.

| Classification | Operational meaning |
|---|---|
| Proven Theorem | A written mathematical proof exists on the stated domain; physical applicability is not thereby established. |
| Conditional Theorem | A proved implication is invoked under additional explicitly tracked model/application conditions; those conditions are not claimed physically verified. |
| Tracked Assumption | A selected input, identification or unverified premise is used openly and linked to dependent claims. |
| Robustness Program | A quantified sensitivity/invariance claim remains to be proved on a declared nontrivial admissible class. |
| Open Theorem Program | A derivation, existence, limit or closure result is sought and has not been established. |
| Falsification Program | A specified candidate or conditional claim is to be tested under a frozen failure rule; adopting the rule is not executing the test. |

All theorems have hypotheses. The first two labels are record-level conventions, not a claim that some theorems are logically unconditional: the register separates a proved proposition from a conditional application record. This six-way scientific-obligation classification supplements, rather than replaces, the eight evidentiary roles in §1.2. Computational records and historical documents retain those documentary roles; a software check is not relabeled a theorem. T1–T8, HA1–HA7, F1–F12 and administrative/empirical gates remain distinct identifier families.

The edition-local `frontier_register.csv` lists the named theorem/program, assumption, failure-mode and implementation-choice entries. Each row has one primary category and a precise limitation. It is an inventory of identified obligations, not a proof of universal completeness or an exhaustive registry of all statements in the manuscript.

#### FC1. Reference Selection Program — T4F

[[CONTRACT:Open Theorem Program]]

**Question.** What physically determines the modular reference pair K and σ=e^(−K)/Z? In the present finite-dimensional benchmarks this pair is an input, not a derived physical object. The working identification is

$$
K=\beta H_{\mathrm{info}},\qquad
H_{\mathrm{info}}\approx H_{\mathrm{phys}}.
$$

**Tracked premise H-K / HK / HA3.** β must have inverse-energy units so K is dimensionless; the approximate equality needs a specified norm, domain and tolerance. It is not established merely by using the same symbol H. HA4 separately records physical reference selection.

K is defined by a normalized Gibbs state only up to an additive scalar: K→K+cI leaves σ unchanged. Centered alignment and φ are unchanged by that shift, but an operator-valued reference-selection law needs a fixed convention or an equivalence class modulo identity. The convention K=−logσ fixes Tr(e^(−K))=1; the convention K=βH instead usually leaves a nontrivial Z. These are compatible after an explicit identity shift, not simultaneous literal equalities without normalization.

**Success criterion.** Derive a physically specified rule, schematically K=F(T_μν,ρ), or the necessary enlarged rule including probe/bath preparation, boundary data, resolution and history, without tuning K to improve the target score. Existence, uniqueness modulo the declared freedom, admissibility and an error domain must be shown. The displayed two-input form is a proposed target, not a proof that stress and state alone contain enough information. The reference need not be equilibrium Gibbs with respect to a physical Hamiltonian merely because a full-rank finite state admits a modular representation.

**Failure criterion.** If predictions vary beyond a predeclared tolerance over physically admissible reference uncertainty, the claimed reference independence or candidate predictive specification fails. Sensitivity to unrestricted unphysical choices is not a universal no-go. A derived law may legitimately predict reference dependence that is physically specified rather than arbitrary. Current status: input reference and tracked H-K assumption; T4F open.

#### FC2. Source Selection Program — T4A–T4E

[[CONTRACT:Open Theorem Program]]

**Objective.** Derive the matter-to-source operator, rather than choose it to make alignment large. A compressed notation for the current typed construction is

$$
T_{\mu\nu}\xrightarrow{\mathcal C}O
\xrightarrow{\mathcal R}\widehat O
\xrightarrow{\Pi}M.
$$

This shorthand inherits the representation, embedding and projection distinctions of Chapter 12. Here R must explicitly include or identify the earlier finite observable representation and Hermitian embedding; Π must identify its domain, metric, basis and rank. It does not silently remove an earlier map. Every benchmark must specify the coarse-graining map, representation/embedding, projection, truncation level and its error, along with the matter stress convention, interaction, probe/bath and coefficient-selection rule.

**Variance audit.** For a declared common reference and a covariance-orthogonal projection of the raw centered source,

$$
f_{\mathrm{retained}}=
\frac{\operatorname{Var}_\sigma(M_{\mathrm{proj}})}
{\operatorname{Var}_\sigma(M_{\mathrm{full}})}.
$$

Require a positive finite raw variance. Report raw and projected scores and the discarded fraction; a different projection metric requires its own interpretation/error accounting and need not have the same Pythagorean fraction. A score whose retention is below the justified frozen threshold cannot support the proposed physical source-selection claim. Passing retention is necessary, not sufficient. The threshold remains REQUIRED — UNSET; a missing threshold means not certified, not automatic acceptance.

**Success criterion.** Supply the physical map, controlled embedding/truncation errors and a valid response domain, then pass its separately specified sensitivity and empirical gates. **Failure criterion.** Hidden source/basis fitting, uncontrolled discarded channels, or failure of the declared candidate thresholds defeats that candidate claim. Source selection remains open even where its covariance lemmas are proved.

#### FC3. Projection Invariance Program — T4H

[[CONTRACT:Robustness Program]]

**Question.** Do admissible implementations preserve the same physical conclusions? Fix a projection class P before computing scores, including comparison maps between represented spaces, a common reference/physical observable convention, error budgets, nondegeneracy and retained-variance requirements. For a pair and for the class define

$$
R_\Pi(\Pi_1,\Pi_2)=|r^2(\Pi_1)-r^2(\Pi_2)|,
\qquad
R_{\mathfrak P}=\sup_{\Pi_1,\Pi_2\in\mathfrak P}R_\Pi(\Pi_1,\Pi_2).
$$

**Success criterion.** Prove that the class supremum is below ε_Π with the admissible class and tolerance declared, and show that the candidate's physical interpretation remains within its projection/truncation error. A sampled pair or grid is not a uniform theorem. Identical projected scores after both maps discard important orthogonal variance are not a successful physical invariance test.

**Failure criterion.** Variation exceeding the declared tolerance or a change of the registered candidate conclusion defeats the claimed invariance on that class. It need not refute all possible projections. Current status: T4H robustness program; no tolerance or uniform bound is supplied by defining R_P.

#### FC4. Continuum and Truncation-Limit Program — T4G

[[CONTRACT:Open Theorem Program]]

**Question.** Does the construction survive a controlled removal of its regulator/truncation? Specify embeddings, reference pairs, sources and states across the refinement family; a matrix dimension N alone is not a continuum-limit prescription. A spatial continuum also requires a declared mesh/cutoff limit, not merely N→∞. Begin at a nondegenerate N_min; N=1 has no nonconstant modular observable and does not define a normalized alignment score.

Seek controlled limits of

$$
r_{KM}^2(N),\qquad \Delta(N),\qquad D_{\mathrm{red}}(N),
\qquad N\ge N_{\min}.
$$

**Success criterion.** Establish a finite, physically interpretable limit and error estimates for the declared family, with uniform domain/nondegeneracy control where ratios are used. Finite-dimensional Gibbs normalization does not guarantee an infinite-dimensional trace-class limit. Any subtraction, renormalization, order of limits or changed observable must be specified before inspecting the result. Relative-entropy convergence does not follow from alignment convergence alone, and finite entropy limits do not guarantee a finite Δ/D_red at scalar zeros.

**Failure criterion.** Nonexistence, uncontrolled regulator dependence or violation of the candidate's stated nonzero-alignment/reduction threshold defeats that limit claim. A limit r²→0 is a possible finite mathematical limit; it fails a useful-alignment claim only when that claim requires alignment bounded away from zero. A few refinements or a high finite-N score is not a continuum proof. Current status: T4G open; HA1 remains tracked.

#### FC5. Smearing Robustness Program

[[CONTRACT:Robustness Program]]

Fix a nontrivial class W of nonnegative weights with specified support, regularity, resolution and integration measure. In flat coordinates the normalization can be written ∫w(x)d³x=1; a different geometry/measure must be declared consistently. With the source algorithm and comparison protocol fixed, define

$$
r_{KM}^2[w],\qquad
R_w=\sup_{w_1,w_2\in\mathfrak W}|r^2[w_1]-r^2[w_2]|.
$$

**Success criterion.** Prove R_w<ε_w, together with acceptable raw-variance retention, nondegeneracy and source/coarse-graining errors. The tolerance and class remain REQUIRED — UNSET for an uninstantiated physical candidate. **Failure criterion.** Exceeding the prespecified tolerance or changing the candidate conclusion defeats its smearing-robustness claim. Pure scaling is already covered by scale invariance and does not test profile dependence. This is the §12.7 program, not a newly completed theorem.

#### FC6. Generator Robustness Program

[[CONTRACT:Robustness Program]]

Every future dynamical claim must label its generator class: thermal-reset benchmark, general GKSL, non-Markovian, or other with an explicit definition. The benchmark form is

$$
\mathcal L(\rho)=-i[H,\rho]
+\gamma(\pi\operatorname{Tr}\rho-\rho),\qquad
\gamma\ge0,\quad\pi\ge0,\quad\operatorname{Tr}\pi=1,
$$

in the declared time/ℏ convention. Specify whether π is a Gibbs target, its source dependence and relation to σ, and whether [H,K]=0 when using the reset closure formulas. The full Hamiltonian-plus-reset law does not inherit a modular span condition without checking its Hamiltonian contribution.

The proposed diagnostic is

$$
R_{\mathcal L}=\sup_{\mathcal L_1,\mathcal L_2\in\mathfrak G}
|r^2(\mathcal L_1)-r^2(\mathcal L_2)|.
$$

This is nontrivial only when the declared construction actually makes the reference/readout/representation depend on L. At frozen K, σ and M, the static geometric score has no generator argument and this difference is identically zero by bookkeeping. That is not evidence for dynamical robustness. Declare what is held fixed and what is rederived without refitting to outcomes.

**Success criterion.** On the relevant class and source/history/time domain, bound the actual generator-dependent susceptibility, closure residual, propagator, reconstruction or trajectory error, with an appropriate norm and tolerance. A source-blind or nonnormal counterexample must not be excluded after inspection. **Failure criterion.** The relevant bound or registered conclusion fails for an admissible generator. Current status: §12.8 robustness program; a convenient reset law does not establish HA6.

#### FC7. Memory Elimination Program — T5B

[[CONTRACT:Open Theorem Program]]

For the explicitly assumed exponential kernel C(τ)=g²e^(−γ_Bτ), γ_B>0, set

$$
R(t)=\int_0^t C(\tau)[x(t-\tau)-x(t)]d\tau.
$$

If |ẋ|≤L_x over the declared history interval, the proved component estimate in §14.2 gives

$$
\sup_{0\le t\le T}|R(t)|\le\frac{g^2L_x}{\gamma_B^2}.
$$

**Success criterion.** Require a bound below a predeclared error budget ε_R in the same units as R on the entire intended domain, not just one favorable time. Derive the kernel from the physical candidate or label it an input. Include initial-layer/slip terms if replacing the finite-time convolution coefficient, and control all additional noise, truncation, stability and state-error terms relevant to the claimed local description.

**Failure criterion.** Any required remainder or validity condition exceeds its budget. Small R is a necessary gate for the stated replacement, not a sufficient proof that a local effective action exists, is unique, is covariant or has the correct fluctuation theory. Exact nonlocal finite-bath calculations remain valid as such without passing a local-limit gate. Current status: component bound proved; general T5B open. ε_R is not the same parameter as ε_Π or ε_w.

#### FC8. Joint State–Metric Program — T6

[[CONTRACT:Open Theorem Program]]

Require consistent constrained variation of (ρ,σ,K,g_μν), including normalization, positivity/domain restrictions, K's dependence on σ, transport, measures and all actual geometry dependence. These are not four independent unconstrained variations. Eliminating K through its modular relation is an equivalent option when done consistently.

**Success criterion.** Derive the coupled equations from the specified complete construction, provide a physical reference update/selection rule, and prove the relevant state and geometric constraints propagate on the chosen initial/boundary domain. No metric variation may hold K or σ fixed when their definition depends on the metric. A genuinely prescribed metric-independent reference remains a restricted model, not the missing fully coupled theory.

**Failure criterion.** Missing dependency terms, loss of physical state admissibility or violated constraints defeats the claimed coupled model. Existing component identities and postulated-action variations do not complete T6. Current status: T6A–T6C open.

#### FC9. Gravity Quarantine Rule — T7

[[CONTRACT:Falsification Program]]

Until the physical T4–T6 route and T7 matching are established, scalar actions, curvature couplings, Yukawa corrections, radial profiles, informational-gravity proposals and warp interpretations may not be presented as derived physical outputs of that route. Each must remain explicitly conditional or exploratory, with its action/metric/source assumptions, solved proposition and missing bridge stated.

This rule does not erase a valid mathematical theorem derived from an assumed action or reclassify an independently established physical theory as unproved. It quarantines the unsupported identification with the Hillbilly Frontier informational construction. A candidate may be tested phenomenologically, but success is not automatically a derivation of its proposed mechanism.

**Success criterion.** Interpretations remain inside their proved domain and any physical bridge is supported separately. **Failure criterion.** An exploratory appendix is promoted to framework-derived gravity or propulsion without the required chain. Current status: scope/falsification rule adopted; T7A–T7C remain open and informational gravity/warp propulsion unestablished.

#### FC10. Observable Prediction Rule — T8E

[[CONTRACT:Open Theorem Program]]

Every source map proposed as a physical predictive candidate must specify an observable prediction and its uncertainty before confirmatory evaluation:

$$
\mathcal S\longrightarrow Q_{\mathrm{pred}}.
$$

The arrow includes the missing dynamics, source amplitude, reference protocol, physical units and observational/calibration bridge; a covariance score alone is not a forecast. A purely mathematical diagnostic source map may still be studied as a diagnostic, but is not called a physically validated prediction map.

**Success criterion.** Derive or explicitly development-calibrate the map, freeze it using permitted pre-origin/development inputs, and issue predictions before inspection of eligible evaluation outcomes. The future/train variance ratio, a spectral anomaly metric and a frozen QSTF statistic are examples of targets for distinct possible studies, not a post-freeze menu.

The present active draft remains exactly the future-block variance protocol of Chapter 22, with its existing score and gated secondary rule. Its training-normalized report does not create an extra endpoint. No spectral/QSTF alternative becomes active through this section. Selection of another target would require a separately specified prospective study and eligibility/freeze process.

**Failure criterion.** No calibrated proxy bridge, undefined uncertainty or outcome-driven target choice prevents the candidate's predictive/confirmatory claim. Current status: T8E open; HA5 remains tracked. “Before data access” means before access to the eligible evaluation outcomes, not a ban on disclosed, permitted development data.

#### FC11. Preregistration Lock

[[CONTRACT:Falsification Program]]

Before any held-out confirmatory evaluation freeze: (1) source map; (2) reference-selection rule; (3) truncation/embedding scheme; (4) generator class and parameter selection; (5) feature extraction and preprocessing; (6) observable/forecast origin and windows; (7) decision/effect-size/robustness thresholds; (8) statistical tests, multiplicity and failure/inconclusive policy. Also freeze eligibility/exposure decisions, masking, uncertainty/calibration, baseline, dependence handling, environment and replication plan as required in Chapter 22.

Generate a canonical SHA-256 manifest, pipeline hash and configuration hash, with exact serialization/file membership and an external immutable timestamp/registration. A hash identifies bytes, not scientific adequacy or investigator ignorance. The existing 13-source/26-file identity ledger can be referenced without reopening the reserved measurement bodies.

**Success criterion.** Execute only the approved registered version on eligible outcomes and report the planned comparisons and deviations. **Failure criterion.** Unreported changes, leakage or post-outcome tuning defeats confirmation. Frozen artifacts themselves are immutable. A necessary amendment or bug correction creates a new version/hash with a disclosed chronology and prospective policy; it cannot retroactively restore blinding or relabel an outcome-informed analysis confirmatory. No public freeze or completed registration is claimed here. All required numerical values/declarations remain unset.

#### FC12. Replication Requirement

[[CONTRACT:Falsification Program]]

For a reproducible result release the analysis pipeline, environment/dependency versions, parameter/seed records, input identities and instructions sufficient for independent re-execution. Publish raw inputs where lawful and permitted; otherwise document controlled access and the resulting reproducibility limits rather than claiming public raw-data availability. Deterministic seeds must be recorded for stochastic procedures; a genuinely deterministic procedure records that a seed is not applicable. Numerical/hardware nondeterminism requires declared tolerances and environment details.

**Success criterion.** An independent executor reproduces the reported tables/figures within prespecified tolerances from the identified inputs, and the prespecified independent empirical replication also supports the claim with dataset/analyst overlap disclosed. **Failure criterion.** Failure of re-execution defeats the reproducibility claim; failure of an eligible independent empirical replication defeats the corresponding replication claim under its rule. One does not automatically diagnose the other.

Re-executing the same data is necessary reproducibility evidence, not by itself independent empirical validation or confirmation of a mechanism. The physical theory is not validated merely by publishing code, seeds and raw data. Current status: release/replication requirements adopted; T8D remains open, and no replication is performed by this consolidation.

### 25.6. Updated Frontier and Dependency Structure

[[CONTRACT:Open Theorem Program]]

**Proved on stated mathematical domains:** T1 matter–state detectability; T2 controlled reduction under contraction/propagator hypotheses; T3A–T3E observable reduction; T4C exact covariance alignment identity; T4D weak-static limiting threshold; T4E.2 centered signed maximum alignment. None is unconditional physical source excitation or full-state reconstruction.

**Tracked assumptions:** H-K/HK/HA3 informational–physical Hamiltonian identification; HA1 controlled finite-dimensional truncation; HA4 physical reference selection; the other HA1–HA7 conditions retain their own distinct records. A declared dimension or convenient reference does not discharge these assumptions.

**Open construction/closure programs:** T3.6 maximal domain; T4A source construction; T4B physical alignment emergence; T4E typed matter-to-source mapping; T4F physical reference selection; T4G continuum/truncation limit; T4H projection robustness; T5 variational emergence and memory elimination; T6 coupled state–metric–reference theory; T7 gravity matching; T8 empirical validation including T8E predictive proxy construction. Smearing, reference and generator robustness remain separate requirements, not consequences of a new label.

The proposed organizing chain is

$$
T_{\mu\nu}\longrightarrow K\longrightarrow M
\longrightarrow r_{KM}^2\longrightarrow\frac{\Delta}{D_{\mathrm{red}}}
\longrightarrow\phi.
$$

**This is an obligation diagram, not a proved functional composition.** K does not determine M without a physical source law; finite-time Δ/D_red is not generally determined by alignment; the quotient is undefined where D_red=0; and neither that ratio nor r² determines the amplitude or time evolution of φ. Only in the stated commuting weak-static domain does the limiting entropy ratio equal η=(1−r²)/r² for nonzero alignment.

A typed dependency description retaining the missing inputs is

$$
(T_{\mu\nu},\rho,\text{probe/bath},\text{boundary and reference protocol})
\longrightarrow (K,\sigma,M,\mathcal L_J),
$$

$$
(K,\sigma,M)\longrightarrow r_{KM}^2,
\qquad
(\rho_0,J,\mathcal L_J,K,\text{reference evolution})\longrightarrow\phi(t).
$$

The first arrow is the central open physical construction. The latter response arrow requires the stated dynamical existence/domain hypotheses. The separately controlled projection/entropy statements and the T8E observable bridge attach to this construction; they cannot replace its missing inputs. Reference selection and source construction are therefore treated as the dominant unresolved problems without claiming that the later gates follow automatically once they are solved.

**Unfilled-control rule.** Every candidate must record reference/truncation classes, stress/embedding convention, retained-variance threshold, projection/smearing/generator tolerances, memory/history budgets, observational bridge, error calibration, eligibility/exposure decisions, decision/multiplicity rules and replication design. An unset control blocks the claim depending on it. This is the enforcement policy for future work, not a completed universe-wide audit of hidden assumptions.

