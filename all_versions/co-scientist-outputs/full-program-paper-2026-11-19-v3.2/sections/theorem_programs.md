### 19.2. T5 — Variational Emergence

T5 is a pair of open theorem programs, not a consequence of closing one observable. An action must be derived in a stated class with a controlled relation to the microscopic dynamics. A formal rewriting of a known equation is not physical emergence.

#### T5A — Action Existence

**Question.** Can the reduced law $\dot\phi=f(\phi,J)$ be obtained from a microscopically justified action $S_{\mathrm{red}}[\phi;J]$, or from an explicitly specified extended/influence-functional description? The action class, source dependence, allowed auxiliary fields, boundary conditions and initial-data correspondence must be stated.

**Success criterion.** Derive the proposed functional from the matter/probe/bath description and show that its stationary or physical-limit equations reproduce the reduced law on a declared domain, with quantified elimination and truncation errors. If response fields, noise, doubling or dissipation terms are required, they are part of the result rather than suppressed notation.

**Obstruction and failure criterion.** A regular first-derivative, single-coordinate local Lagrangian generally has a second-order Euler–Lagrange equation. An affine-velocity ansatz $L=A(\phi,t)\dot\phi-V(\phi,t)$ instead gives $\partial_t A+\partial_\phi V=0$, not a generic first-order relaxation law for arbitrary initial data. Thus existence of an ordinary one-real-field action cannot be presumed. Adding a multiplier to impose $\dot\phi-f=0$ encodes the equation but does not derive its physical origin. Uncontrolled memory would invalidate a claimed local scalar action; failure of this particular action class alone does not prove that memory is necessary, because an extended local dissipative description may be relevant.

**Current status: open.** The independent-scalar action in Appendix C is not a derivation of an action for the informational coordinate.

#### T5B — Memory Elimination

**Question.** Can elimination of discarded matter, probe and bath variables yield a time-local reduced description in a specified scale regime?

**Success criterion.** Derive any memory kernel, initial-slip and noise terms before approximating them; establish a controlled local limit with a uniform error estimate on a declared time/source-frequency domain. State whether the claim concerns the retained mean, state reconstruction or fluctuations, since locality of one need not imply locality of the others.

**Failure criterion.** A non-negligible memory or noise contribution, an invalid scale separation, or loss of the claimed accuracy over the stated interval defeats the local approximation in that regime. Retaining the kernel or enlarging the state space is a legitimate revised description, not a proof of the original one-field local claim.

**Current status: open as a microscopic elimination theorem.** Exact time-local observable closure in the prescribed reset model does not by itself derive elimination of a physical bath's memory.

### 19.3. T6 — State–Metric Coupling

T6 is split into joint variation, consistency and reference dynamics. It is not completed by introducing a metric into a previously fixed-background formula.

#### T6A — Joint Variation Program

**Present content.** The proved fixed-reference reduction uses $\rho$, $\sigma$ and $K$ on a prescribed background. The wider manuscript already contains metric ansatzes, metric-response algebra and a conditional independent-scalar gravitational action involving $g_{\mu\nu}$. What is missing is a closed coupled informational state–reference–metric theory, not the symbol $g_{\mu\nu}$ itself.

**Required variations.** A joint construction must account simultaneously for

$$
(\delta\rho,\ \delta\sigma,\ \delta K,\ \delta g_{\mu\nu}).
$$

These are four dependencies to account for, not four unconstrained independent variations. The adopted modular relation is

$$
\sigma=\frac{e^{-K}}{\operatorname{Tr}(e^{-K})}.
$$

Consequently, under the fixed-fiber identification of Appendix A.4,

$$
\delta\sigma=-\Omega_\sigma\left(\delta K-\operatorname{Tr}(\sigma\delta K)I\right),\qquad
\Omega_\sigma(B)=\int_0^1\sigma^sB\sigma^{1-s}\,ds.
$$

The trace constraints, positivity domain and identity-shift freedom of $K$ must also be respected. One may eliminate dependent variables or impose their defining relations with constraints; varying $\sigma$ and $K$ freely while discarding their relation is not the required theory. If the internal Hilbert-space identification itself changes with the metric, its transport and associated response terms require specification.

**Success criterion.** Produce closed coupled equations without freezing any of the four sectors by hand, with the modular, normalization and geometric constraints treated consistently. Derive the reference and metric response and include the matter/probe/bath/source-apparatus accounting needed for a closed physical system. Legitimate gauge fixing, boundary conditions and derived constitutive relations must be distinguished from dropping a response term by assumption.

**Failure criterion.** A variation that omits a dependent-state/reference/metric response, violates the modular relation or conservation constraints, or leaves an externally prescribed sector while claiming complete closure does not meet T6A. A deliberately fixed-background or externally driven model may remain valid in its stated narrower scope.

**Current status: open.** Appendix A.4 supplies component variation formulas, not the missing coupled dynamics.

#### T6B — Consistency Conditions

**Question.** Can the proposed coupled equations preserve admissible states and constraints and satisfy the conservation identities appropriate to their physical symmetries?

**Success criterion.** Establish normalization, Hermiticity and positivity, and complete positivity where a reduced quantum-channel description is claimed. Show propagation of the modular/geometric constraints, a well-posed initial/boundary-value formulation in the asserted regime, and covariant total stress accounting when a closed generally covariant description is claimed. Any stability or no-ghost conclusion requires its own branch- and approximation-specific analysis.

**Failure criterion.** Loss of state admissibility, an inconsistent constraint evolution, unexplained stress exchange or an instability inside the claimed operating regime invalidates that candidate or forces a smaller domain. Conservation of an isolated probe is not required when its derived exchange with the bath is explicitly included; conservation of the complete closed system is the relevant target.

**Current status: open for the joint theory.** Positivity of the specified reset channel and consistency of the conditional gravity branch are component results, not a proof of T6B.

#### T6C — Reference Dynamics

**Question.** What physical law or protocol selects and evolves $\sigma$ and hence $K$, and how does that choice respond to matter, bath and metric changes?

**Success criterion.** Derive reference evolution or an adiabatic/reference-selection law from a stated preparation or environmental model, respect the modular relation, and include all induced terms in the evolution of $\phi$ and the entropy budget. State which limiting procedure, if any, justifies a fixed reference and bound its error.

**Failure criterion.** Retuning the reference after observing the desired alignment or gravity result does not establish reference dynamics. Nor does setting its derivative to zero without a physical regime. A justified fixed-reference benchmark remains useful but is not a closed evolving-reference theory.

**Current status: open.** The fixed and reference-following thermal protocols are known to yield different responses; neither is universally selected by the present mathematics.

### 19.4. T7 — Information-to-Gravity Matching

T7 requires a physically identified metric and controlled matching, not only similarity of equations or a prescribed lapse.

#### T7A — Coupling Structure

**Question.** Does a completion of T5–T6 generate a curvature coupling of the candidate form

$$
\int d^4x\sqrt{-g}\,F(\phi)\mathcal R,
$$

or a different allowed operator structure? Here $F$ denotes the total coefficient of this candidate curvature term in the matched description; its physical value is not supplied by notation.

**Success criterion.** Derive the operator content, coefficients, units, matter coupling and physical metric from the microscopic/effective construction, with its approximation errors and field-redefinition conventions specified. Determine whether the proposed $F$ actually occurs rather than assuming it must.

**Failure criterion.** Inserting $F(\phi)\mathcal R$ by hand, identifying a bath rate with a Lorentzian mass, or importing the conditional Appendix C action without equivalence does not derive the coupling.

**Current status: open.** The original nonminimal action is a retained conditional calculation and matching target.

#### T7B — Einstein Limit

**Question.** Is there a controlled branch or limit reproducing Einstein gravity for the physical matter/clock metric?

**Success criterion.** Solve the coupled scalar/state and metric background conditions, match the gravitational normalization to physical matter sources, control any extra scalar force and reference/bath contribution, and demonstrate the claimed Einstein limit with quantified corrections. A constant scalar must satisfy its own equation as well as the metric equation; it cannot simply be held constant to remove an unwanted interaction. The coefficient of a curvature term alone need not equal the measured Newtonian coupling when additional fields mediate forces.

**Failure criterion.** An inserted Einstein–Hilbert term, an assumed Schwarzschild metric or agreement obtained only after supplying the desired mass normalization does not establish emergence of the Einstein limit.

**Current status: open for the informational theory.** The source-normalized conditional branch is not a solution of this matching problem.

#### T7C — Observable Deviations

**Question.** Which physical clock, trajectory or gravitational-response observables differ from the matched Einstein limit, in a regime where the theory is controlled?

**Success criterion.** Derive observables in the physical matter metric, including nuisance parameters, uncertainty and approximation errors, and identify at least one discriminating comparison with a justified baseline. Separate effects already fixed by input calibration from actual predictions.

**Failure criterion.** A coordinate-dependent feature, an adjustable background reinserted as a prediction, or a fit without a derived observable map does not identify a physical deviation. Predictive QSTF utility alone would not identify informational gravity.

**Current status: open.** No new gravitational deviation or observational confirmation is asserted here.

### 19.5. T8 — Observational Validation

T8 is an empirical-gate program, not a collection of mathematical existence theorems. Its four stages define what would make a test eligible, prespecified, held out and independently checkable. Completing software checks is not equivalent to passing these gates.

#### T8A — Cohort Eligibility

**Question.** Is the proposed confirmatory cohort eligible in light of access, exposure, selection and dependence history?

**Success criterion.** Obtain the required investigator declarations, assess prior exposure and outcome access, document selection and source overlap, and justify the intended holdout claim before confirmatory evaluation. If an archive cannot support a clean holdout claim, state that limitation and choose an eligible alternative or explicitly exploratory analysis.

**Current status: open.** The 13-source reservation and 26 hashes are preparation/provenance records only. Declarations remain unsigned, measurement bodies remain excluded, and historical hash access is not proof of investigator ignorance. No new measurement retrieval or unblinding is authorized by this program.

#### T8B — Frozen Protocol

**Question.** Can the target, baseline, features, fitting/tuning rules, forecast origin/horizon, primary score and uncertainty procedure be fixed before confirmatory outcomes are inspected?

**Success criterion.** Complete development and causal leakage tests on eligible development data or mocks, establish feasibility, freeze the implementation and externally register the author-approved protocol with an explicit success/failure rule. A software commit alone does not freeze all scientific choices or establish preregistration.

**Current status: open.** The deferred QSTF protocol below lists decisions still needed; no missing parameter is invented here.

#### T8C — Held-Out Test

**Question.** Does the prespecified method outperform the identical justified baseline on eligible held-out outcomes under the registered rule?

**Success criterion.** Execute the frozen comparison without confirmatory retuning, report uncertainty and every declared primary outcome, and separate protocol deviations from confirmatory results. Only meeting the prespecified statistical criterion supports the tested predictive claim. A correctly conducted negative or imprecise test is a valid scientific result, not grounds for changing the criterion after inspection.

**Failure criterion for a confirmatory claim.** Leakage, post-outcome selection or tuning, ineligible holdout data, or failure to meet the registered performance rule prevents that claim. Even a positive result would establish tested predictive utility, not by itself the physical mechanism of T7.

**Current status: open; no confirmatory outcome has been evaluated by this revision.**

#### T8D — Replication

**Question.** Does the result survive an independently specified replication using appropriately independent data and analysis?

**Success criterion.** Register and execute the replication, disclose dataset/analyst overlap and dependence, reproduce the baseline and target definitions, and report agreement, disagreement and heterogeneity under a prespecified rule. Independence requirements must fit the claim; reusing the same outcomes in another software run is reproducibility, not an independent empirical replication.

**Current status: open.** Neither software reruns nor repeated analysis of the reserved cohort would alone complete this gate.

