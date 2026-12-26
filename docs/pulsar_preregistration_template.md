# Pulsar preregistration template — DRAFT / NOT REGISTERED

## 22.1. Pulsar preregistration template — draft, not registered

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** This variance-proxy plan is a draft with no registration or outcome evaluation. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


**Administrative state: DRAFT / NOT FROZEN / NOT REGISTERED / NO HELD-OUT OUTCOMES OPENED BY THIS REVISION.** This is a proposed template, not an approved analysis plan. Eligibility declarations remain unsigned and the reserved measurement bodies remain excluded. Historical hash-only access is disclosed in Appendix I and is not proof of investigator ignorance.

This edition selects exactly one proposed operational proxy: **future-block timing-residual variance**. The earlier proposal to score individual future absolute residuals is retained as a superseded planning record in Appendix L. It is not a second active endpoint or an option that may be substituted after registration. No anomaly, spectral or alternative QSTF endpoint is selectable after this protocol is frozen.

## 22.2. Freeze stage and required fields

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** All scientific and administrative fields must be filled and externally frozen before outcome access. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


Before accessing an eligible held-out evaluation block, the author must approve and externally register a completed protocol containing:

1. The matter/source map, coarse-graining, representation, embedding, basis/rank rule and channel coefficients or development-only fitting algorithm.
2. The reference-selection rule, H-K assumption/error, smearing class, generator class and their validity domains.
3. The causal feature extractor, timing/noise baseline, units and every hyperparameter and preprocessing rule.
4. Cohort eligibility/exposure decisions, forecast origins, future windows, epoch/frequency selection, missing-data and exclusion policies, and minimum sample-size requirements.
5. The reduction and robustness thresholds, the observational proxy bridge and all uncertainty/calibration rules.
6. The primary statistic, gated secondary statistic, joint decision rule, power/feasibility assessment and independent replication plan.
7. The canonical protocol text, source/environment manifests, public immutable registration URL, timestamp and SHA-256 digest of the final frozen artifacts.

**Required values not supplied here:** eligibility approval; origins/windows; source-map physical parameters; basis/truncation and error budgets; admissible reference/smearing/generator sets; robustness tolerances; reduction tolerance; proxy function; calibrated uncertainties/covariance; numerical decision thresholds; replication cohort; and author approval. They remain `REQUIRED — UNSET` until justified and filled before outcome access.

Preregistration separates planned from exploratory evaluation [R4]; it does not repair historical exposure. A locally generated hash is not a public registration, investigator declaration or evidence of blinding. This revision supplies no public digest or registration claim for an unfinished protocol. After completion, compute the digest of the frozen canonical artifacts and record it in the external immutable registration; any subsequent amendment must be timestamped and treated under the registered deviation policy.

## 22.3. Prediction stage and missing proxy bridge

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** Alignment does not predict a timing variance without the missing proxy bridge. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


For each eligible pulsar $i$, use only inputs causally available before its frozen forecast origin to construct

$$
M_i,\qquad r_i^2,\qquad
\eta_i=\frac{1-r_i^2}{r_i^2}\quad(r_i^2>0).
$$

Report raw/projected operators, projection/coarse-graining errors and every degenerate case. A zero-variance source has undefined normalized alignment; $r_i^2=0$ does not permit division to form finite $\eta_i$. The registered policy must handle those cases without outcome-dependent exclusions.

The predictive target requires a bridge of the form

$$
Q_i^{\mathrm{pred}}=\mathcal G_{\theta,\mathrm{proxy}}
(M_i,r_i^2,\eta_i;\text{pre-origin inputs}).
$$

The function $\mathcal G$ and its uncertainty must be physically justified or explicitly development-calibrated and then frozen. **No such predictive bridge is derived by this edition.** Covariance alignment and an entropy-reconstruction bound alone do not predict a timing variance in seconds squared. Without HA5 and the required dynamical/calibration inputs, numerical pulsar predictions cannot be produced honestly and the protocol is not execution-ready.

## 22.4. Exactly one operational observable

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** Only the specified future-block variance is the proposed operational target. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


Let $r_{ik}$ denote a timing residual in seconds relative to a timing solution and noise baseline fitted/frozen without the evaluation block. For the preregistered future block of $n_i\ge2$ selected rows, define the single proxy

$$
\overline r_i=\frac1{n_i}\sum_{k=1}^{n_i}r_{ik},\qquad
Q_i^{\mathrm{obs}}=\frac1{n_i}\sum_{k=1}^{n_i}(r_{ik}-\overline r_i)^2.
$$

This definition uses the divisor $n_i$, not an interchangeable post-hoc choice of degrees-of-freedom correction. The proxy has units of seconds squared. Computing the evaluation block's mean as part of its observed variance is an outcome operation; it must not feed back into pre-origin features, model fitting or the frozen baseline. Uneven cadence, multifrequency dependence and common noise must be represented in the preregistered uncertainty/calibration model, not ignored by counting rows as independent measurements.

The variance proxy is not a measurement of $\Delta/D_{\mathrm{red}}$ or physical time dilation by definition. A claim connecting them requires the missing observational bridge.

## 22.5. Evaluation statistics and calibration assumptions

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** The quadratic score needs a justified covariance/calibration model; rank is a gated secondary endpoint. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


After the freeze and eligibility gates are satisfied, evaluate

$$
e_i=Q_i^{\mathrm{obs}}-Q_i^{\mathrm{pred}}.
$$

The proposed primary statistic is the covariance-aware quadratic score

$$
\chi^2=e^\top V^{-1}e.
$$

For independently calibrated errors with $V=\operatorname{diag}(s_i^2)$, this reduces to

$$
\chi^2=\sum_i e_i^2/s_i^2.
$$

Here $s_i$ is the uncertainty of a variance prediction and has units of seconds squared; it is not the reference density operator $\sigma$. The full covariance must include the uncertainty sources specified by the registered procedure. Its invertibility, any regularization and treatment of nuisance parameters must be frozen. Correlated pulsars or non-Gaussian finite-block variance errors do not automatically produce a chi-square null distribution merely because the score is named $\chi^2$. A justified analytic distribution or development-only/mocked calibration, with feasibility and power checks, is required.

Spearman correlation between $Q^{\mathrm{pred}}$ and $Q^{\mathrm{obs}}$ is the proposed secondary statistic. Ties, constant predictions, missing entries and uncertainty handling require a fixed rule. Because the requested success rule uses it as a gate, it is a **gated confirmatory secondary endpoint**, not an optional exploratory diagnostic. Joint calibration and any multiplicity implications must be registered.

Low quadratic error can result from inflated uncertainty, and rank agreement alone does not show calibrated amplitude or improvement over a strong baseline. The identical justified baseline must be evaluated under the same frozen rules. Any claim of added predictive utility requires its own prespecified matched-baseline comparison; it is not supplied by these two scores alone.

## 22.6. Decision rule and falsification scope

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** Failure tests the registered pipeline conditional on auxiliary assumptions, not the entire framework. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


The proposed composite pass rule is

$$
\chi^2\le c_\chi,\qquad
\rho_S\ge c_\rho,\qquad
\text{independent preregistered replication passes}.
$$

Both thresholds and the replication rule are `REQUIRED — UNSET`. No post-outcome substitution or adjustment is permitted. Degenerate statistics, inadequate power and protocol violations must follow the preregistered failure/inconclusive policy rather than be silently discarded. A valid negative or inconclusive result is reportable scientific evidence, not permission to tune and relabel the same test confirmatory.

Failure rejects the registered predictive claim for the **specified pipeline and auxiliary assumptions**. It does not automatically isolate the source map $\mathcal S$: the proxy bridge, H-K identification, reference, generator, uncertainty model or eligibility claim may be responsible. Attribution to $\mathcal S$ requires those auxiliary links to be independently supported. The algebraic reduction identities and the entire framework are not falsified by one candidate's predictive failure.

## 22.7. Eligibility and execution gate

**Assumptions.** An eligible cohort and all registered modeling/calibration decisions; required fields are currently unset. **Definitions.** Single variance proxy, source pipeline, quadratic score and gated rank statistic. **Theorem Statement.** No execution or completion claim is permitted while eligibility and required fields remain unset. **Proof or Proof Obligation.** The proof obligations below are required; no missing physical derivation is supplied. **Success Criteria.** Complete the stated derivation, domain and validation gates. **Failure Criteria.** An unmet gate, unsupported bridge or hidden tuning defeats the completion claim. **Current Status.** Draft; not frozen or registered.


The template is complete only after all required fields are filled, causal/leakage tests and uncertainty calibration pass on permitted development material, exposure eligibility is resolved, the author approves the plan, and the final artifacts are externally registered before confirmatory outcome inspection. Replication must use appropriately independent data/analysis and report overlap and dependence.

No investigator declaration, protocol registration, external publication of a hash, cohort retrieval, outcome unblinding, prediction, significance calculation or replication is performed by writing this template. The source-map and observational-proxy programs remain open.

