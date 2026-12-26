### 5.8. T3.6 — Reduction Domain Characterization

**Status: open theorem program, organized around existing proofs and counterexamples.** The objective of T3.6 is not to enlarge the certificate by assertion, but to identify the maximal domain in which it remains valid. Maximality must be relative to a specified model, reference protocol, error budget and ordering of state/history classes. There need not be a single largest domain across different models or inequivalent error criteria.

First distinguish the domains of the proved results:

| Result | Established domain | What is not inferred |
|---|---|---|
| T3.1 entropy projection | Finite dimension, full-rank fixed reference and an interior retained mean; coherent states allowed | Small discarded entropy or dynamical attraction |
| T3.2–T3.4 observable decomposition, bound and closure criterion | A prescribed, sufficiently regular trace-preserving GKSL law, fixed reference and observable; noncommuting operators allowed | Every generator closes the observable, or an exactly closing observable reconstructs the state |
| T3.5 trajectory bound | Common prescribed input, a common existence domain, uniform scalar Lipschitz control and an integrable residual envelope | Uniform long-time state reduction or stability without these bounds |
| Section 7.5 state-reduction certificate | Aligned, one-sided targets and initial Gibbs-segment states, with curvature/full-rank bounds, within the instantaneous-rate reset model | The same coefficient for other sources, arbitrary initial states or a delayed microscopic bath |

The following property table refers specifically to extension of the **state-reconstruction certificate**, not to the already more general projection and observable theorems.

| Property | Status and precise scope |
|---|---|
| Weak source | Proven on the declared aligned one-sided interval, for all admissible model-input histories and initial segment states |
| Finite source | A bounded, small but finite interval is already certified; larger-amplitude domains and their tolerance-dependent coefficients remain open |
| Sign-changing source | A counterexample exists to an unrestricted homogeneous relative bound at scalar zeros; restricted or mixed absolute/relative extensions remain open |
| Arbitrary coherent initial states | Observable closure can already hold, but the unrestricted homogeneous relative state bound is false; useful coherent-state domains or prespecified absolute budgets require additional proofs |
| Noncommuting generators | T3 observable bounds already apply to general specified GKSL laws; an extension of the particular state certificate is open and must check closure and transverse control separately |
| Time-delayed bath | A derived delay/memory-aware state certificate is open; the instantaneous-rate theorem is not a microscopic bath-response derivation |

The numerical coefficient $0.0010951$ in Section 7.5 is not merely a sampled trajectory result: its convex-mixture proof covers the entire declared source-history domain. That domain includes finite amplitudes $-0.001\le J(t)\le0$, not only an infinitesimal-source limit. The general estimate $B^2a^2/(4\mu c)$ supplies a starting point for testing other segments when its hypotheses are verified; it does not guarantee that a desired tolerance survives a larger segment.

For a proposed domain record the initial-state set, allowed source histories, generator class, reference protocol, time interval and error budgets. Prove uniformly on that declared domain either the homogeneous bound or the prespecified mixed bound

$$
\Delta(t)\le\delta_{\mathrm{rel}}D_{\mathrm{red}}(\phi(t))+\varepsilon_{\mathrm{abs}},\qquad
\varepsilon_{\mathrm{abs}}\ge0.
$$

With $\varepsilon_{\mathrm{abs}}=0$, any state having $\phi=0$ but $\rho\ne\sigma$ is an immediate obstruction. In the present nonconstant-$K$ model, sufficiently small off-diagonal perturbations of the full-rank reference provide such coherent initial states: they preserve the retained mean, but their discarded relative entropy is positive. The sign-changing example in Section 7.6 is a dynamical obstruction of the same relative-error type, not a failure of observable closure.

**Success criterion.** Establish the quantified bound for every state/history/time in a specified class, determine how its constants change with the class, and identify sharp boundary obstructions where possible. Claim maximality only if exclusion or necessity arguments support it; otherwise report a proved sufficient subdomain.

**Failure criterion for an extension.** One admissible counterexample invalidates its universal claim. A failure may instead motivate a smaller domain, an absolute entropy budget, extra retained observables or an explicit memory description. Changing the model or error criterion must be declared rather than presented as an automatic enlargement of the original certificate.

