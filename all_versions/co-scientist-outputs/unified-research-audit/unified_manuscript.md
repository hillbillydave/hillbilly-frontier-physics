# Observer-Dependent Information Geometry: A Consolidated Framework, Numerical Repairs, and Tests Across Domains

**Working synthesis prepared for David E. Blackwell**  
Hillbilly Storm Chasers Research Division · ORCID 0009-0001-8447-9113

**Status — v1.1, 17 November 2026.** This is a proposed replacement manuscript integrating the research program represented by 29 Academia profile records, with duplicate records and distinct versions identified separately. It is not a claim that every page, reference, dataset or repository has passed a complete audit. The accompanying coverage ledger identifies the actual review depth. Original publications and code remain unchanged. Collaborative material from Blackwell and Ian Beardsley is credited to both authors; final manuscript authorship requires contributor review and agreement.

> The observer carries an instrument into the storm. The instrument shapes the record; whether it changes the world is a separate question.

## Abstract

We consolidate the ODIM, ODIM-U, Quiet Scalar Time, Foundry and Hillbilly Frontier research program into a common mathematical specification while separating descriptive information geometry from hypotheses about physical spacetime. The observational layer consists of a declared measurement channel, a likelihood or feature map, and a positive information metric. Residual-weighted durations are distinguished from relativistic proper time. A capacity-to-expansion ratio is retained as an optional lapse postulate rather than a consequence of an invalid Hessian transformation. Earlier CMS calculations are recast as path geometry of nine published cross-section bins, with measurement errors and analysis-choice sensitivity retained. New checks reproduce all four rounded coefficient pairs in Frontier III, but reveal that its printed radial stencil differs from its appendix implementation. A conservative shell-volume discretization with an energy-dissipating implicit update supplies a checked replacement. The superconductivity example also requires correction: its printed material knobs give approximately 299.35 K and 2.946×10⁷ A/m² under the stated phenomenological equations, rather than the quoted pair. A corrected inverse solves both equations simultaneously at fixed loss. Oscillator and field simulations are retained as effective models, without interpreting imposed frequencies, prescribed trajectories or positive quadratic energies as evidence for propulsion. A shared measurement-to-geometry interface now specifies conditional connections among the modules, including the additional calibration and dynamical assumptions each connection requires. The result is a testable research specification, not an established unified theory of gravity or a demonstration of the proposed devices.

## 1. Purpose and source organization

The common question across these papers is how finite observational access affects the geometry used to describe a system. The program applies that question to pulsar residuals, collider cross sections, galactic dynamics and controlled simulations. These applications share mathematical tools, but they do not automatically share one experimentally established physical mechanism.

This consolidation replaces repeated introductions with a single specification. The source register assigns W01–W29 to the profile records. It preserves the original Frontier paper separately from Parts II and III: the concept DOI for the original title now resolves to Part III. Duplicate CMS and superconductivity records are not counted as independent studies. A record labeled ODIM-U v1.2 also retrieves the identical PDF represented elsewhere as v3.0; the file, not its catalog label, determines what was reviewed.

Statements have three statuses throughout this manuscript:

- **Checked construction:** an explicitly defined mathematical or computational result supported by the supplied verification.
- **Model assumption:** a selected mapping, action, metric, interpolation, constitutive law or boundary condition.
- **Open physical hypothesis:** a proposed relation to an independently measurable clock, force, material state or spacetime geometry that has not been established by the calculations.

**Notation.** \(\Pi\) denotes capacity, \(E\) the expansion/radial field, and \(\mathcal E\) the radial energy; they are not interchangeable. \(T_Q\) is the residual-weighted duration and \(R_Q\) its span-normalized ratio. \(S\) denotes observed-residual magnitude, \(S_{\rm geo}\) the optional metric-derived statistic, and \(\tau_{\rm phys}\) physical proper time. Symbols reused locally, such as \(q\) for a collider proxy or an oscillator coordinate, are defined in their own module and are not identified across modules.

Using common notation does not upgrade an assumption to a result. Similar threshold plots in different applications are not independent demonstrations of a universal transition.

## 2. A measurement-first information geometry

### 2.1. Observer as a measurement channel

Let z denote an underlying model variable and y a recorded outcome. A specified observer O has a measurement channel K_O(y|z), giving

\[
p_O(y\mid\theta)=\int K_O(y\mid z)\,p(z\mid\theta)\,dz. \tag{1}
\]

The channel includes declared resolution and noise assumptions. When this likelihood is available and regular, its information metric is

\[
H^{(O)}_{ab}(\theta)=\int p_O(y\mid\theta)
\partial_a\log p_O\,\partial_b\log p_O\,dy. \tag{2}
\]

It is positive semidefinite and is positive definite only in identifiable directions. If a dataset is instead embedded through a chosen feature map F, a positive weighting matrix can define a useful feature metric, but it is called phenomenological unless it has been derived from a likelihood. This distinction corrects the unrestricted use of “Fisher-type” in the CMS implementation.

A simple checked example makes observer dependence operational. For a Bernoulli parameter θ and a binary-flip probability e, independent of θ,

\[
p_O=e+(1-2e)\theta,\qquad
H_O=\frac{(1-2e)^2}{p_O(1-p_O)}. \tag{3}
\]

For 0<θ<1 and 0≤e≤1/2, H_O does not exceed 1/[θ(1−θ)]; at e=1/2 it vanishes. Information loss is therefore not generally an invertible coordinate transformation between observers. A transformation tensor alone cannot recover distinctions removed by the channel.

### 2.2. Relative entropy and its domain

For finite-dimensional density matrices with the necessary support condition, retain

\[
D(\rho\Vert\sigma)=\operatorname{Tr}[\rho(\log\rho-\log\sigma)]. \tag{4}
\]

A reference state and the map from measurements to states must be supplied. A local quantum-field-theory implementation requires its own algebra/reference construction; writing a formal local density matrix does not complete it.

The earlier assertion that relative entropy “never decreases” under a common channel is removed. A checked two-outcome example decreases from 0.192745 to 0.045701 under common mixing toward the uniform state. Neither sign of dD/dt follows for arbitrary time-dependent states and references without further dynamics. In particular, a reference that changes with time contributes its own derivative.

Relative entropy is dimensionless in a fixed logarithmic convention. It is not directly comparable with a density quoted in bits per cubic metre. Any information-density bound needs an explicit volume and conversion convention. The numerical “Blackwell limit” is not used here as a verified universal constant.

### 2.3. Hessians, pullbacks and geometric curvature

For a feature map F:U↦X and an ambient metric H,

\[
G(U)=J_F(U)^T H[F(U)]J_F(U). \tag{5}
\]

This is a metric pullback. It is not generally the raw Hessian of the reparameterized scalar divergence:

\[
\frac{d^2D}{du^2}=D_{\xi\xi}(\xi')^2+D_\xi\xi''. \tag{6}
\]

The second term may be removed at a specified stationary point, not merely because a coordinate is monotone. A positive information metric also cannot acquire Lorentzian signature through a real invertible coordinate change. Spacetime structure is introduced separately below.

A determinant, a turning angle, a density Hessian and a Riemann curvature tensor are different quantities. Each must be named for what is actually calculated. If the covariant derivative in a proposed equation □g_ab is the Levi-Civita derivative of that same metric, metric compatibility makes its left side identically zero. A nontrivial metric evolution therefore needs a different, explicitly specified operator and consistent symmetric equations; the earlier schematic ODIM wave equation is not adopted as a closed field law.

### 2.4. Shared mathematical interfaces, with explicit limits

**Checked construction:** a specified observation model and a differentiable feature map admit the constructions below. **Model assumption:** selecting that observation model, feature weights, calibration or dynamics. **Open physical hypothesis:** identifying different modules with one physical mechanism. The third status does not follow from the first two.

Distinguish a likelihood-derived matrix from a selected feature weight:

\[
\mathsf I_O(\theta)=H^{(O)}(\theta),\qquad
G_O(\theta)=J_{F_O}^{T}\mathsf W_O(F_O(\theta))J_{F_O}. \tag{B1}
\]

Here the first object is Eq. (2); the second is Eq. (5), with the ambient weight renamed \(\mathsf W_O\) to avoid calling it information derived from a likelihood. A positive-definite \(\mathsf W_O\) gives a positive-definite pullback only when the feature Jacobian has full column rank. Otherwise it gives a semidefinite form, and null directions require explicit treatment. In the CMS construction the three observer weights are analyst choices, not three experimentally identified detector channels. Writing the channel in Eq. (1) does not demonstrate that it has been calibrated for every application.

For a tangent displacement in a regular likelihood model, define

\[
d_O^2=\Delta\theta^T\mathsf I_O(\theta)\Delta\theta. \tag{B2}
\]

This is a local tangent norm. It approximates squared geodesic distance for small displacements under the usual smoothness and nonsingularity restrictions; it is not an exact finite-displacement distance in an arbitrary coordinate chart. Likelihood information gives a dimensionless norm. It therefore cannot be substituted directly for a timing residual measured in seconds.

An **optional, new statistic**, distinct from the existing residual magnitude, is

\[
S_{\rm geo}(t)=t_*\psi(d_O(t)),\quad t_*>0,
\qquad
T_{Q,\rm geo}=\int_{\mathcal I}
\frac{S_{\rm ref}}{\max(S_{\rm geo},\epsilon)}
B\!\left(\max(S_{\rm geo},\epsilon)\right)dt. \tag{B3}
\]

The scale \(t_*\) has time units; choose a dimensionless nondecreasing \(\psi:[0,\infty)\to[0,\infty)\) with \(\psi(0)=0\). This function, the displacement estimator and the reference point are specified choices. This defines a conditional functional of a chosen information geometry. It does not prove that \(S_{\rm geo}\) equals the smoothed pulsar residual \(S\) in §3. No existing pulsar catalog is recomputed or reinterpreted using (B3).

A limited example shows what an actual calibration would require. For one measured variable with likelihood \(Y\sim\mathcal N(\mu,\sigma_r^2)\), known constant \(\sigma_r>0\), and only \(\mu\) varied,

\[
\mathsf I_{\mu\mu}=\sigma_r^{-2},\qquad
 d_O=\frac{|\Delta\mu|}{\sigma_r},\qquad
 \sigma_r d_O=|\Delta\mu|. \tag{B4}
\]

This relates the chosen norm to a contrast of model means. An observed residual is not automatically that mean contrast: an estimator, reference and smoothing rule still have to be supplied. Estimating the variance or adding other parameters changes the information matrix. Equation (B4) is an example, not a fitted PTA likelihood.

The same feature interface supports uncertainty calculations. For an affine map \(F(U)=AU+b\), finite second moments give the exact identity \(\Sigma_F=A\Sigma_UA^T\). For a smooth nonlinear map the corresponding first-order approximation is

\[
\Sigma_F\simeq J_F\Sigma_UJ_F^T,\qquad
\operatorname{Var}(\ell)\simeq
(\nabla_U\ell)^T\Sigma_U\nabla_U\ell. \tag{B5}
\]

The approximation needs a specified covariance and sufficiently local fluctuations. For a path functional, \(U\) collects all uncertain bin inputs; cross-bin covariance is not silently discarded. The CMS repair instead also rebuilds nonlinear features in every replica. Neither approach identifies an experimental covariance from marginal error bars alone. Once a module selects an energy, response map or lapse law, that extra choice is stated separately; it is not claimed to have been derived from (B1).

## 3. Quiet Scalar Time as a residual-weighted duration

**Checked construction:** the statistic and dependent-coordinate identities below. **Model assumption:** smoothing, reference, floor, boost and gap policy. **Open physical hypothesis:** any relation to independently measured proper time. The optional information-distance statistic (B3) does not replace the following observed-residual definition.

For a declared timing solution, let residuals R_i and epochs t_i be expressed in seconds. A nonnegative normalized time-distance kernel defines a smoothed residual magnitude S_i. A centered Hann kernel uses the plus-sign taper 1+cos(πΔt/h) inside its support, not the center-suppressing minus-sign formula printed in QSTF v2.

Define S_*=max(S,epsilon), with epsilon>0 disclosed, and

\[
B(S_*)=1+\frac{a}{1+\exp[(S_*-S_q)/w]},
\quad a\ge0,\quad w>0, \tag{7}
\]
\[
f_Q=\frac{S_{ref}}{S_*}B(S_*),\qquad
T_Q=\int_{\mathcal I}f_Q(t)\,dt,\qquad
R_Q=\frac{T_Q}{s},\quad s=t_{end}-t_{start}. \tag{8}
\]

S_ref, S_q, w and epsilon have residual-time units. T_Q is a duration-valued statistic; R_Q is dimensionless. It is not a measured proper-time dilation solely because it has duration units. The unamplified setting is a=0, equivalent to the earlier BOOST_FACTOR=1. It retains inverse-residual weighting.

For positive unregularized S, f_Q decreases with S. Backend or processing differences therefore affect the result by construction. Changing S_ref alone rescales both T_Q and R_Q. Comparisons require a shared declared reference, smoothing policy and observation selection.

The three plotted coordinates obey

\[
T_Q=R_Qs. \tag{9}
\]

They supply two independent inputs, not three independent temporal dimensions. Choose a positive reference span \(s_*\), write \(u=s/s_*\), and use the dimensionless Euclidean embedding \((R_Q,T_Q/s_*,u)=(R_Q,R_Qu,u)\). Its induced metric and Gaussian curvature are

\[
G_Q=\begin{pmatrix}1+u^2&R_Q u\\R_Q u&1+R_Q^2\end{pmatrix},
\quad K_Q=-\frac1{(1+R_Q^2+u^2)^2}. \tag{10}
\]

Here \(u\) is a normalized observation span, not the residual magnitude \(S\).

Thus a curved two-dimensional surface may sit inside a flat three-axis plotting space. This checked result replaces both “three independent times” and det(g) as curvature. The chosen axis normalization affects the induced geometry and is not a new astrophysical measurement.

The new shared numerical core rejects invalid parameter values and conflicting duplicate-time summaries using explicit exceptions. It distinguishes the integral of sampled weights from a nonlinear weight integrated through an assumed continuous signal. It also reports full span and supported duration separately when large gaps are excluded. These repairs do not constitute a new timing fit or complete repair of every timing-file parser.

Earlier exploratory residual catalogs remain descriptive. Their original orphan-pulse and cross-family physical-time claims are not retained as established results. The recorded implementation audit found defects even though its 728 catalog ratios reproduced under their current settings. A complete observational test still needs matched source subsets, an appropriate timing/noise model and calibrated out-of-sample evaluation.

### 3.1. The surviving rate-coordinate chain rule

Independently of the residual statistic, let \(\phi\) be a scalar coordinate and \(\lambda\) a declared evolution parameter. On a smooth invertible branch with \(a_\phi(\phi)=d\phi/d\lambda\ne0\),

\[
\lambda-\lambda_0=\int_{\phi_0}^{\phi}
\frac{d\varphi}{a_\phi(\varphi)},\qquad
\partial_\lambda=a_\phi\partial_\phi. \tag{Q1}
\]
\[
\partial_\lambda^2D
=a_\phi^2D_{\phi\phi}
+a_\phi a_\phi'D_\phi. \tag{Q2}
\]

These are chain-rule identities for a twice differentiable scalar \(D\), not a gravity law. The second term remains unless its product vanishes under a stated restriction, such as \(D_\phi=0\) or \(a_\phi'=0\). Zeros of the rate and pulse/reset discontinuities require separate branch or matching treatment. Neither \(\lambda\) nor the duration statistic \(T_Q\) is identified with \(\tau_{\rm phys}\) by these equations. The rate \(a_\phi\) is distinct from the dimensionless boost amplitude \(a\) in Eq. (7).

## 4. Foundry ratio and physical spacetime: a conditional bridge

Use signature (−,+,+,+) and write an ADM line element as

\[
ds^2=-N^2c^2dt^2+h_{ij}(dx^i+\beta^i dt)(dx^j+\beta^j dt). \tag{11}
\]

For a trajectory with coordinate velocity v^i,

\[
\left(\frac{d\tau_{phys}}{dt}\right)^2
=N^2-\frac{h_{ij}(v^i+\beta^i)(v^j+\beta^j)}{c^2}. \tag{12}
\]

Retain, only as an optional constitutive assumption,

\[
N_O^2=\frac{\Pi_O}{E},\qquad \Pi_O>0,\quad E>0. \tag{13}
\]

\(\Pi_O\) and \(E\) must have matched units. Only with zero shift and the **length-valued** temporal coordinate \(x^0=ct\) does \(g_{00}=-\Pi_O/E\) follow directly from the identity choice in Eq. (13). For stationary zero-shift observers, \(d\tau_{\rm phys}/dt=\sqrt{\Pi_O/E}\), not \(\Pi_O/E\).

A more general constitutive interface can be written, without adopting another fitted law,

\[
f=\Pi_O/E>0,\qquad N_O^2=\mathcal N_O(f),\qquad
\mathcal N_O:(0,\infty)\to(0,\infty),\quad
\mathcal N_O(1)=1,\quad \mathcal N'_O>0. \tag{B6}
\]

Positivity, normalization and monotonicity in (B6) are assumptions, not consequences of an information metric. The working choice remains \(\mathcal N_O(f)=f\); no alternative function is fitted here. Specifying a lapse leaves the spatial metric, shift, source and gravitational constraints undetermined. If this lapse depends on fields being varied, its variation must also be included: one cannot impose (B6) inside an action and silently keep equations derived while holding the metric fixed. An information observer, a coordinate transformation and a physical detector with stress-energy are distinct objects; the model must specify which changes are intended.

Under the original dimensionless conventions, identifying \(E=a_\phi\) and \(\Pi=D_{\phi\phi}\) in (Q2) gives \(-D_{\lambda\lambda}=-E^2\Pi\) when the drift term vanishes, not \(-\Pi/E\). A raw scalar Hessian is not thereby a physical lapse. Equation (13) therefore is not derived by that argument. Enforcing it with a Lagrange multiplier is a postulate implemented by the action, not an independent proof of the postulate. A coordinate component g00 also cannot be inserted into a purported covariant constraint without specifying the required frame or clock structure.

A vanishing coordinate lapse or g00 is not, by itself, a complete horizon criterion. The full metric, domain and causal structure are required; with nonzero shift, g00=0 and N=0 are different conditions. The CMS disagreement mask and software threshold flags are not assigned spacetime causal meaning.

## 5. A proposed scalar sector with explicit signs

The ODIM-U v3.5 action already includes an Einstein–Hilbert term, so it is not a derivation of that term from information alone. Its written +alpha g^mu nu partial_mu phi partial_nu phi term gives negative homogeneous kinetic energy for alpha>0 under the signature used here. The printed scalar equation also does not follow from that sign with the displayed potential. Generic nonminimal and derivative-curvature terms need separate variations and stability analysis; positivity of a Fisher matrix does not settle their energy conditions.

For a limited alternative, define the following **new candidate effective sector**, in c=hbar=1 units:

\[
S_{eff}=\int d^4x\sqrt{-g}\left[
\frac{M_{Pl}^2}{2}\mathcal R
-\frac12 Z(\phi)\nabla_\mu\phi\nabla^\mu\phi-V(\phi)
\right]+S_m,\quad Z(\phi)>0. \tag{14}
\]

If phi is dimensionless, Z has mass-squared units and V mass-to-the-fourth units. The scalar stress and equation are

\[
T^{\phi}_{\mu\nu}=Z\partial_\mu\phi\partial_\nu\phi
-g_{\mu\nu}\left[\tfrac12 Z(\nabla\phi)^2+V\right], \tag{15}
\]
\[
Z\Box\phi+\tfrac12 Z'(\nabla\phi)^2-V'=0. \tag{16}
\]

This is an explicit effective-model assumption, not an established informational source of gravity. If phi is to equal a particular measured relative entropy rather than be an independent field, that relation must be imposed consistently before varying the states and metric. No such microscopic identification is presumed here.

A constant solution at phi0 requires V'(phi0)=0. Recovering GR without an added cosmological term also requires V(phi0)=0 and vanishing scalar gradients. This permits curved GR solutions; it does not imply that every informational equilibrium is Minkowski spacetime. The proposed quadratic-plus-quartic potential may be chosen with a stationary zero minimum. The earlier phi log(phi)−phi example is not nonnegative as printed and is not adopted without a new normalization and equilibrium specification.

### 5.1. Open variation of the original ODIM-U action

The working scalar sector is Eqs. (14)–(16). It is **not equivalent to, and is not claimed to reproduce, the original ODIM-U v3.5 action**. The pinned source's additional terms requiring their own joint variation include \(\beta\phi\mathcal R\), \(\gamma(\nabla_\mu\phi\nabla_\nu\phi)\mathcal R^{\mu\nu}\), and the contractions \(\lambda_1g^{\mu\nu}F^{\rm cl}_{\mu\nu}+\lambda_2g^{\mu\nu}F^{\rm q}_{\mu\nu}\). The derivative-curvature term is not simply a separately specified \(\mathcal R^2\) term; other versions must be checked on their own terms.

Open dependencies include the parameter fields used in the information-metric pullbacks, their state dependence, and the variations of both \(\rho\) and the reference \(\sigma\) if \(\phi=D(\rho\Vert\sigma)\) is imposed. A metric-dependent reference or modular Hamiltonian cannot be held fixed without declaring that approximation. Boundary terms, coupled stress conservation and the full stability/constraint analysis remain unresolved. No claim about the full action's ghost freedom or energy conditions is inherited from the minimal replacement.

## 6. Radial dynamics: corrections to Frontier II and III

### 6.1. The printed Part II action

Part II uses

\[
\mathcal S=4\pi\int r^2\left[\tfrac12(\Pi')^2-\tfrac12(E')^2
+\tfrac12(M')^2-V+\gamma(f')^2\right]dr,
\quad f=\Pi/E. \tag{17}
\]

Writing Q=(r²f′)′, direct variation gives

\[
(r^2\Pi')'+r^2V_\Pi+\frac{2\gamma}{E}Q=0, \tag{18}
\]
\[
-(r^2E')'+r^2V_E-\frac{2\gamma\Pi}{E^2}Q=0,
\qquad (r^2M')'+r^2V_M=0. \tag{19}
\]

> **Part II equations superseded.** The equations displayed in the original Part II manuscript do not follow from its written action. In this synthesis, the accepted variations of that action are exclusively Eqs. (18)–(19), for constant \(\gamma\), \(E\ne0\) and variations with compatible boundary conditions. The originally printed equations are obsolete for subsequent analysis. These corrected equations are not substituted for the different Part III gradient-flow model.

Its entropy proxies also fail the claimed normalization: \((\Pi+E)/(\Pi+\alpha E)\) equals one only in a special case. A scalar term p log(p/q) alone is not a normalized two-outcome relative entropy and can be negative. One possible **replacement**, not an algebra-only correction, is \(p=\Pi/(\Pi+\alpha E)\) and the Bernoulli divergence D[(p,1−p)||(1/2,1/2)].

The radial gradient block in Eq. (17), evaluated at \(\Pi=E=1\), has determinant −1 for every \(\gamma\), so it is indefinite. **Minimum-energy stability claims for that written unconstrained functional are withdrawn.** A later stability claim would require an explicitly specified admissible perturbation space and a second-variation analysis, or a changed energy/action labeled as such. This does not settle existence of stationary saddle solutions, nor does a static radial action alone prove a dynamical ghost.

A 1/r mode requires the appropriate massless exterior equation. It does not follow generically after discarding restoring terms whose linearized masses have not been shown to vanish. The coefficient −2GM/c² also needs source normalization and matching; it is not determined by choosing the symbol M for a field.

### 6.2. The Part III functional and correct flow geometry

Part III supplies a simpler quadratic functional, nonnegative for \(\kappa_f,\kappa_E>0\), \(\lambda,\eta>0\), \(\beta\ge0\), with the prescribed source held fixed:

\[
\mathcal E=\int_0^R r^2\left[
\tfrac\lambda2(f-1)^2+\tfrac\beta2(f-O)^2
+\tfrac{\kappa_f}2(f')^2+\tfrac{\kappa_E}2(E')^2
+\tfrac\eta2(E-1)^2\right]dr. \tag{20}
\]

Its printed practical flow is the exact gradient flow **with respect to the weighted inner product** <u,v>=∫r²uv dr, under compatible boundary conditions:

\[
f_t=-\lambda(f-1)-\beta(f-O)+\kappa_f\Delta_r f,
\quad E_t=-\eta(E-1)+\kappa_E\Delta_r E, \tag{21}
\]

where Delta_r u=r⁻²(r²u′)′. The distinction from an unweighted functional derivative removes an unnecessary continuum ambiguity. The E equation is decoupled from f in this selected model. The observer term is explicit forcing toward O; no Schwarzschild target is inserted, but the response is not source-free spontaneous structure.

The p.6 printed discretization and appendix differ. Applying the printed formula to u=r² gives 10+2h²/r², tending to 10 instead of 6. The appendix's double-centered composition instead gives 6+2h²/r² in the smooth interior. That composition has a checkerboard blind spot and is not automatically the negative adjoint of the discrete energy derivative at boundaries.

Reconstructing the appendix reproduces all four rounded published coefficient pairs, but those published values are **historical last-logged diagnostics**, not terminal-state coefficients. They remain in the earlier audit record solely for reproduction. The table below instead recomputes the same finite-window fit from each actual terminal field, using the appendix's unchanged operator and the same \(10\le r\le25\) fit window:

| Observer | Actual terminal model time | Terminal C0 | Terminal C1 |
|---|---:|---:|---:|
| Gaussian | 5.001 | 0.997880701 | 0.045643093 |
| Power-law | 5.001 | 0.999844507 | 0.004290012 |
| Exponential | 5.001 | 0.997895225 | 0.069487607 |
| Flat | 1.501 | 0.999760435 | 0.004931172 |

These are finite-window coefficients, not universal asymptotic charges or results of the conservative replacement in §6.3. The terminal sample for Flat differs from its last log at 1.4; the others differ from their logs at 5.0. The v1.1 verification supplement retains both records and checks that return-only instrumentation leaves every original integration/logging result unchanged.

### 6.3. Conservative replacement and its energy law

For cell faces r_i and centers between them, define shell weights

\[
m_i=(r_{i+1}^3-r_i^3)/3. \tag{22}
\]

Shared face fluxes use r_face² times the neighboring difference divided by separation. Use zero flux at the origin and a declared outer Dirichlet value, matching the appendix's outer constraint rather than its “free” boundary prose. The resulting stiffness K is symmetric. For the f block write

\[
\mathsf M\dot f=-\mathsf Hf+b,
\quad\mathsf H=\kappa_f\mathsf K+(\lambda+\beta)\mathsf M. \tag{23}
\]

Backward Euler solves

\[
(\mathsf M+\Delta t\,\mathsf H)f^{n+1}
=\mathsf Mf^n+\Delta t\,b. \tag{24}
\]

For the quadratic energy E_h=½fᵀHf−bᵀf+constant, putting d=f^{n+1}−f^n gives

\[
E_h(f^{n+1})-E_h(f^n)
=-\frac{d^T\mathsf Md}{\Delta t}-\tfrac12d^T\mathsf Hd\le0. \tag{25}
\]

This provides a discrete dissipation guarantee when M is positive and H positive semidefinite. It is stronger than observing decreasing energy in four runs. It does not remove temporal discretization error: backward Euler remains first order in time. The replacement operator gives Delta_r(r²)=6 on every non-outer cell, including the origin cell.

The conservative replacement is deliberate: it is **not bit-for-bit trajectory-identical** to the original appendix. Coefficients computed with one operator are not reported as results of the other.

In an unforced exterior, the stationary perturbation u=f−1 obeys kappa_f Delta_r u−(lambda+beta)u=0, whose decaying homogeneous mode is exp(−mu r)/r with mu²=(lambda+beta)/kappa_f. Long-range observer forcing can instead dominate the particular solution. A finite-window C0+C1/r fit does not establish an unscreened gravitational 1/r law.

### 6.4. A conditional host for the radial energy—not a derived gravity bridge

A spatial energy cannot simply be added to a four-dimensional action as in the proposed expression (B7) of the discussion: the time measure, sign, units and dynamics would be missing. A consistent **formal fixed-background host** for Eq. (20) is instead specified separately. Express coordinates and fields in declared model units, define

\[
V_r=\tfrac\lambda2(f-1)^2+\tfrac\beta2(f-O)^2
+\tfrac\eta2(E-1)^2,
\qquad
S_r=\int d^4x\sqrt{-g}\left[
-\tfrac{\kappa_f}{2}g^{\mu\nu}\partial_\mu f\partial_\nu f
-\tfrac{\kappa_E}{2}g^{\mu\nu}\partial_\mu E\partial_\nu E-V_r\right]. \tag{B7}
\]

The background metric and external scalar source \(O\) are held fixed in this hosting calculation. This is a new conditional representation, not an additional physical sector adopted in Eq. (14), not the indefinite Part II action, and not a claim that a single field \(\phi\) already describes the independent fields \(f,E\). Physical normalizations would have to be supplied before combining sectors with dimensionful coefficients.

For a static zero-shift metric \(ds^2=-N(r)^2dt^2+A(r)^2dr^2+r^2d\Omega^2\), angular integration gives

\[
S_{r,\rm static}=-4\pi\int dt\int dr\,NA r^2
\left[\frac{\kappa_f}{2A^2}(f')^2+
\frac{\kappa_E}{2A^2}(E')^2+V_r\right]. \tag{B7R}
\]

Only in the flat-background specialization \(N=A=1\), with matching model-unit normalization, does this become \(-4\pi\int dt\,\mathcal E\) with \(\mathcal E\) from Eq. (20). Static spherical symmetry alone is insufficient: a nonconstant lapse or radial metric factor changes the functional. If \(N=N(f)\) from (B6) is imposed before variation, additional lapse-variation terms appear. Thus (B6), (B7) and the original flow cannot all be asserted as an unchanged self-consistent coupled theory.

Variation of the Lorentzian host produces second-order field dynamics. The first-order relaxation in Eq. (21) remains a **separate dissipative model assumption**, defined as weighted gradient flow, not a consequence of static reduction. With a time-independent \(O\), unit mobilities in the chosen model units and vanishing boundary work, it gives

\[
\frac{d\mathcal E}{dt}=-\int r^2\bigl[(\partial_t f)^2+
(\partial_t E)^2\bigr]dr\le0. \tag{B7D}
\]

For a time-dependent source, the balance gains the external-work contribution

\[
\left.\frac{d\mathcal E}{dt}\right|_{\rm source}
=-\beta\int r^2(f-O)\partial_tO\,dr. \tag{B7W}
\]

It has no fixed sign. Treating \(O\) as a function of a measurement channel requires a calibrated source map, for example a declared \(\mathcal S_O\) mapping channel-predicted data to \(O\); no such calibrated map is supplied here. A closed gravitational theory would also have to account for the source's stress and energy exchange. Neither that closure nor the Einstein equations follows from this formal host.

## 7. Application modules and what they establish

### 7.1. CMS cross-section geometry

**Checked construction:** feature pullbacks, path integration and the stated error-scenario calculations. **Model assumption:** feature definitions, weights, interpolation, ordering and covariance scenarios. **Open physical hypothesis:** no common spacetime or clock interpretation is adopted.

The audited time-engine data are nine bins from **inclusive photonuclear D⁰ production at 5.36 TeV**, CMS-HIN-24-003, HEPData 10.17182/hepdata.156822.v1. They are not raw detector events or the different coherent-production measurement at 5.02 TeV cited in the original text. The earlier Boundary-Regime analysis must likewise retain its actual bin/proxy provenance rather than inherit a mislabeled process.

Its six features depend on three chosen coordinates \(U=(x,q,\sigma)\), so the pullback has three independent inputs by construction. It is a concrete instance of (B1):

\[
F:U\mapsto\mathbb R^6,\qquad
G_O=J_F^T\mathsf W_OJ_F,\qquad
L_O[\gamma]=\int_{s_0}^{s_1}
\sqrt{\dot\gamma^TG_O(\gamma)\dot\gamma}\,ds. \tag{B8}
\]

Here \(\gamma\) is a declared path in three-input space and \(s\) its integration parameter, not physical time. No Fisher-information interpretation is assigned to the selected \(\mathsf W_O\). The repaired continuous path, linear in those inputs in the original bin order, has observer lengths 52.413199, 12672.722289 and 40074.505528. The legacy departing-point totals are different quantities and remain available for reproduction.

Exact ambient distances, surface-constrained paths and graph routes are not equated. The ambient product metrics can be flattened analytically, but their derived surface need not be flat. Two eight-element local optimizations remain unconverged. The metric sweeps, rebuilt-feature uncertainties and bin-order tests demonstrate conditional sensitivity, not invariant physical aging.

The independently interpretable measured-bin integral is 14.7982 mb, preserving the source selection and D⁰/anti-D⁰ averaging. Uncorrelated statistical propagation gives 0.9005 mb. Complete systematic covariance remains unavailable from aggregate errors. The existing 56-test CMS repair is retained as a separate numerical component.

### 7.2. Galactic dynamics and Mercury

**Checked construction:** the sign/slope counterexamples and cancellation in the imposed solar ratio. **Model assumption:** the selected kinematic law, source profile and imposed solar metric. **Open physical hypothesis:** an independently derived informational source of gravity.

For a static zero-shift metric with temporal factor \(A=-g_{00}\), the weak-field metric potential is \(\Phi_N=c^2(A-1)/2\). This has the opposite sign to the potential used with v²=r Phi′ in the original ratio-law paper. A power A proportional to r⁻p also does not produce a nonzero flat rotation curve under the printed force prescription: its speed scales as r⁻p/2. The proposed p=2 condition gives declining speed.

The repository's additive halo-speed law and the printed ratio-potential law are different operational models. The earlier model-comparison audit approximately reconstructs the repository's joint objective, but that is not reproduction of the manuscript's component fits or projected dwarf Jeans analysis. Neither model is imported here as an established replacement for dark matter. A repaired empirical study needs independently constrained baryons, the correct projected dispersion observable, identifiable parameters and held-out galaxies/radii.

For empirical continuation, **H-C is the designated operational baseline**, using the halo function from repository commit `2e9c3c87797fd6d3aabc2b96d618601b46935c91`; the incompatible printed H-P force prescription is retired. This is a model-selection policy, not evidence that H-C is correct. Retain the source's clipping rule for exact historical reproduction; use independently constrained baryons and the actual projected stellar observable before new inference. No galaxy refit is performed in this revision.

The solar paper imposes \(\Pi=E[1-2GM/(rc^2)]\) and the Schwarzschild spatial metric. Its internal expansion parameter cancels from the ratio. Its orbital equation and precession are therefore retained as **conditional consistency with the imposed metric**, not as an independent derivation of its equilibrium or uniqueness. Parts II and III do not currently close that gap. No independent source-normalized derivation of the solar coefficient or a galaxy-specific relativistic metric is established by the reviewed versions.

### 7.3. Oscillator, warp-field and virtual-vehicle studies

**Checked construction:** effective oscillator equations and the separately audited reference numerics. **Model assumption:** inertia, potential, coupling, forcing and prescribed trajectories. **Open physical hypothesis:** that the original information geometry produces those dynamics. Resonance is presently an effective postulate; the three proposed geometry routes remain unresolved.

The corrected resonance model distinguishes 1 Hz from angular frequency 2pi rad/s. The identity involving h/hbar fixes a dimensionless factor; it does not determine an independent physical eigenfrequency. A constant informational product metric is flat in its internal directions and does not generate the claimed oscillator curvature.

Retain a positive-inertia effective model with explicit potential and coupling,

\[
S=\int d\tau\left[\tfrac m2\dot q^2+\tfrac J2\dot b^2
-\tfrac k2q^2-\tfrac{J\Omega_b^2}2b^2-\chi qb\right]. \tag{26}
\]

Its coupled frequencies depend on \(m,J,k,\Omega_b,\chi\); generic coupling splits them. The frequency can be specified as a matching choice. It is not interpreted as evidence for an information-driven engine. The existing repaired oscillator document supplies nonlinear restrictions and an optional explicitly auxiliary geometric representation.

For the field simulation, retain the verified zero-shift damped-wave reference problem. The printed velocity-first update is first order in time, not leapfrog; second-order replacements are available in the earlier numerical audit. Prescribed 5c center motion is an input trajectory, not a predicted propulsion result. A nonnegative quadratic field diagnostic is not an all-observer spacetime energy-condition test or a calibrated engine-energy budget.

The virtual-vehicle paper prescribes T(Q)=alpha_T|Q| and feedback-based hover/recovery. It is retained as a control simulation. A physical force model would need a momentum-exchange mechanism and calibration. In its vertical equation, the term labeled g0 must either be a downward force or be multiplied by mass if it denotes an acceleration; the stated “offset” does not supply that calibration. Simulated hover is not independent evidence of antigravity.

The Kerr-descent stress-strain model likewise remains a numerical dynamical analogy. Its displayed baseline dr/dtau=−sqrt(2M/r) has no spin parameter and cannot by itself supply a general Kerr infall model. Step-number coincidences, clipping, adaptive clock factors and externally forced reversal require convergence and invariant-event checks before being interpreted as horizons or singularities.

### 7.4. Superconductivity: checked algebra, unvalidated material map

**Checked construction:** forward algebra and the fixed-loss inverse. **Model assumption:** the response coefficients and material-control map. **Open physical hypothesis:** the existence of a material realizing those outputs, including any room-temperature claim.

Retain the Blackwell-channel equations as an uncalibrated phenomenological response map, not a demonstrated superconducting material. Its four named subchannels are equal to one scalar in the base model. The additional I parameter does not enter the displayed outputs.

The mathematical interface is a response map, not a consequence of the selected feature metric:

\[
(T_c,J_c)=\mathscr R(A_B,C_{\rm eff};L). \tag{B9}
\]

For the printed doping 0.1826, strain −0.038, pressure 23.6 GPa and disorder 0.49, the equations give

\[
A_B=0.38828,\quad C_{eff}=3.30114677,
\quad T_c=299.351871\ {\rm K},
\quad J_c=2.9461485\times10^7\ {\rm A/m^2}. \tag{27}
\]

These are model outputs, not measurements. They do not reproduce the quoted 295 K and 2.56×10⁷ A/m² pair. At fixed loss L, a consistent two-equation inverse uses

\[
C_{eff}=\frac{J_c+1.71\times10^6L}{6.075\times10^6+9.5\times10^6A_B}, \tag{28}
\]

and substitutes it into the full Tc equation. At L=0, targets 295 K and 2.5×10⁷ A/m² give \(A_B=0.29860089\) and \(C_{\rm eff}=2.80529824\). This repairs the algebraic target solution, not its material realization. The four controls \((x,\varepsilon,p,d)\) map through the three active combinations \((A_B,C,L)\), with \(C_{\rm eff}=C(1+0.35A_B)\). The displayed linear four-to-three map has a nonzero null direction, so distinct controls can have identical predicted outputs. **A unique material recipe is not identified.** Introducing \(C_{\rm eff}\) does not supply an additional independent observable.

### 7.5. Holagraph optics and engineering boundaries

**Checked construction:** the distinction between coherent/incoherent sums and the stated ideal momentum budget. **Model assumption:** emitter fields, coherence and detector/viewing response. **Open physical hypothesis:** a usable display or tactile architecture. Photon-pressure load-bearing walls are not supported by the stated power budget.

The original coherent model uses |sum E_n|²; v2 explicitly uses an incoherent sum of intensities. These are separate forward models. An intensity isosurface is not automatically a visible free-standing surface or a pressure-bearing material. A thresholded voxel set and STL export are numerical geometry, not solidification of light. The hardware thermal-interface material and the numerical threshold labeled TIM must remain distinct.

For the source's single ideal-reflection pressure law, a fully intercepted optical power P gives F=2P/c. At 20 kW, F is approximately 1.334×10⁻⁴ N. One newton would require about 150 MW in that model. Neither feedback nor a plotted intensity threshold supplies the missing momentum budget. No human-exposure test is proposed.

A defensible next study is calibrated optical field synthesis with a specified viewing mechanism, aperture and source-to-eye map. A tactile interface requires a separately justified force carrier and safety analysis. The existing comparator report identifies relevant precedents; no global priority claim is made here.

### 7.6. Atmospheric applications

**Checked construction:** no new forecast-skill result is claimed here. **Model assumption:** proxy definitions, calibrated sensor channel and predictive model. **Open physical hypothesis:** any added physical mechanism beyond an ordinary data-fusion forecast.

The weather papers propose information proxies from geomagnetic and satellite records. Subtracting a magnetic baseline does not by itself define an energy or time-valued informational flux. The quoted sub-picosecond clock synchronization, gravitational lag and 18–22-minute predictive lead need calibration records, timestamped forecasts and independent outcomes. No such predictive skill is established by the selected passages reviewed here.

Retain the data-fusion question as a prospective forecast study. Predeclare the target, lead time and reference forecast; split events by time/location; account for ordinary meteorological covariates and sensor artifacts. Neither attention-dependent weather coupling nor a universal computation-tax interpretation is retained as an established physical result.

### 7.7. Cosmology and cross-domain phase claims

**Checked construction:** the lapse-only counterexample below. **Model assumption:** lapse maps and any proposed scale-factor dynamics. **Open physical hypothesis:** an informational explanation of acceleration or a cross-domain phase transition.

The Foundry condition \(\dot E>\dot\Pi\) does not by itself establish cosmic acceleration. As a counterexample, choose dimensionless \(E=\exp(2Ht)\), \(\Pi=1\) and \(N=\exp(-Ht)\), with H>0, in a metric with constant spatial scale factor a=1. The inequality holds, but the transformation dτ=N dt gives a static flat metric and a remains constant in physical proper time. A cosmological prediction needs equations for the scale factor, matter and light propagation, not a lapse ratio alone. No dark-energy equation of state or distance–redshift prediction is certified here.

Likewise, \(\Pi/E=1\) is an algebraic normalization condition, not a universal phase-transition theorem. A physical transition requires an order parameter and dynamics tied to measured response. This applies to the material, optical, cosmological and collider uses of the same threshold language.

## 8. Cross-domain tests and acceptance criteria

Each application must supply a forward observation map and a comparison that is not guaranteed by its definitions.

Before examining held-out outcomes, freeze the observable, nuisance treatment, numerical tolerance or statistical rejection rule. The following are required tests, not results already obtained.

| Module | Required observable and control | Falsifiable criterion |
|---|---|---|
| Measurement channel | Calibrated outcome frequencies/score information; uninformative binary-flip channel at e=1/2 as control | Estimated information must agree with the declared channel within the preregistered sampling tolerance; a parameter signal in the uninformative control invalidates calibration |
| QSTF | Matched-source residual statistics across backends; injected residual/noise catalogs processed identically as controls | Reject a claimed added physical effect if its statistic is accounted for by the timing/noise/control pipeline; any claim about S_geo=S needs a separately validated calibration |
| CMS geometry | Integrated lengths on the same declared curve; analytic ambient bounds and reversed/subdivided parameterizations as controls | Require same-curve length agreement within quadrature tolerance and no surface length below the ambient lower bound; different bin order is reported as a different path |
| Galaxies, H-C | Held-out rotation speeds or projected stellar dispersions; fixed external baryons and common baseline/nuisance models | Reject the specified parameterization if its preregistered held-out residual test fails; never substitute circular speed for measured dispersion |
| Solar metric | Source-normalized metric coefficient and predicted orbital observable; imposed Schwarzschild metric as a consistency control | Independent derivation fails if the target coefficient/metric must be inserted; reproducing the control alone does not pass |
| Radial flow | Manufactured u=r² operator response, mesh/time convergence and discrete energy balance; analytic value Delta_r u=6 | Wrong non-outer response or violation of the derived fixed-source energy identity beyond numerical tolerance fails the implementation; changing O requires source work |
| Resonance/field | Untuned mode frequency and response; matched ordinary oscillator and numerical convergence controls | A geometry-emergence claim fails if the target frequency is inserted in the metric/potential or is not predicted before fitting; simulator motion alone is not a force measurement |
| Material response | Independently measured Tc and Jc on held-out material/condition pairs; a calibrated response baseline | Reject predictive use if the frozen map fails its specified held-out error test; algebraic target matching does not pass material validation |
| Optical architecture | Calibrated intensity, visibility and force versus power; ordinary mirror momentum budget and background detector signals as controls | Reject a load claim that exceeds its specified momentum budget without an independently measured force carrier; intensity thresholding alone cannot pass |
| Weather | Timestamped outcomes at fixed lead time; ordinary meteorological forecast and sensor-artifact controls | Reject claimed added forecast skill if it fails the preregistered prospective comparison; retrospective selected events are not the test set |

For model selection, use the same observable and nuisance assumptions. A reproducible calculation is necessary, but it is not evidence that its physical interpretation is unique. Synthetic simulations, repeated records and processing variants are not independent empirical confirmations.

## 9. Reproducibility and audit boundary

**The 44-check notebook includes counterexamples to original claims. A passing counterexample check means the old claim failed, not that it was validated.** The prior executed notebook contains 44 named cross-paper checks; the shared repair module has 40 passing unit tests. The source appendix reconstruction reproduces the rounded Part III coefficients but is explicitly separate from the new finite-volume solver. The previous CMS package retains its separate 56-test suite. The v1.1 supplement adds 20 passing targeted symbolic/numerical checks, including exact Part II variations, the conditional Gaussian example, static-reduction factors and unchanged-history/terminal-state checks. These counts refer to different verification records, not independent physical confirmations.

The notebook and JSON record the new calculations. The manifest records all 29 profile records, selected full texts, checksums, actual coverage and source-to-section decisions. Existing detailed audits are cited as prior workspace evidence; their observational catalogs and all original repositories were not rerun in this consolidation. Several long papers received targeted rather than page-by-page review. Every bibliography entry, legal clause and engineering implementation has not been independently validated.

**Known open code/data paths:** the complete QSTF timing-input/parser/export/report workflow; version-linked original material, vehicle and Kerr repositories; the atmospheric forecast validation set and prospective timestamps; and the original ODIM-U nonminimal/state-dependent variations. No completion is claimed for these paths.

The coverage register's selected page spans identify locations reviewed, not automatically every page fully read. Where historical logs do not distinguish complete-page reading from selected passages, that uncertainty is retained rather than converted into an invented exact coverage claim. Remaining text, figures and references are not certified by a neighboring page span.

The peaceful-use intent is retained as an ethical preference. Existing source licenses are neither revoked nor silently relicensed. The legal text is kept separate from scientific evidence, and its enforceability is not certified here.

## 10. Conclusion

The program can be consolidated around a measurement-first account of observer-dependent information geometry, with explicit residual diagnostics and checked effective dynamics. The consolidation repairs algebra, numerical operators and terminology where those repairs can be demonstrated. It removes unsupported physical conclusions from the results while preserving them, when meaningful, as questions with stated tests.

Equations (B1)–(B9), (Q1)–(Q2) and the radial hosting calculation provide shared mathematical interfaces, not one derived physical mechanism. No single verified physical derivation yet connects the pulsar statistic, collider feature metric, capacity ratio, gravitational action, superconducting map and optical-device proposal. That connection must be supplied by an operational model and discriminating observations; it cannot be obtained by giving different quantities the same name. The present manuscript defines a consistent place to begin that work and a record of which bridges remain to be built.

## Acknowledgments and source credits

For Ashley, Jesse, Ayden and Kylee, whose place in the author's work is retained without treating personal dedication as a physical assumption. The collaborative resonance and three-dimensional field papers are credited to David E. Blackwell and Ian Beardsley. Source authorship, licensing and final contributor roles must be checked before public redistribution or submission.

## Appendix A — Source register

The accompanying `corpus_inventory.md` supplies the complete W01–W29 provenance and coverage register; the citation list follows below so this manuscript remains readable on its own. Duplicate records are labeled, not counted as independent studies. Self-citation across the series does not independently validate its shared physical hypotheses.

### Authored-source citations

**[W01]** David E Blackwell, Ian Beardsley. *Three-Dimensional Simulation of Informational Warp-Bubble Dynamics: A Numerical Exploration of the ODIM-U / Beardsley Unified Framework*. https://doi.org/10.5281/zenodo.20028584.

**[W02]** David E Blackwell, Ian Beardsley. *Informational Geometry, the 2π-Hz Resonance, and Warp-Drive Dynamics Without Exotic Matter*. https://doi.org/10.5281/zenodo.19864167.

**[W03]** David E Blackwell. *The Hillbilly Frontier The Storm-Chaser's Guide to the Observer-Dependent Universe*. https://doi.org/10.5281/zenodo.19531294.

**[W04]** David E Blackwell. *Observer‑Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data*. https://doi.org/10.5281/zenodo.19393462.

**[W05]** David E Blackwell. *Holagraph Slabs: Engineering the Geometry of Empty Space (Hillbilly Storm Chasers Research Division)*. https://doi.org/10.5281/zenodo.19261796.

**[W06]** David E Blackwell. *Storm-Chaser Physics: The Blackwell Channel and the Emergence of Room-Temperature*. https://doi.org/10.5281/zenodo.19227817. Duplicate publication record; see inventory.

**[W07]** David E Blackwell. *The Hillbilly TOE Foundry: A Projection‑Capacity Framework for Emergent Time and Observer‑Dependent Physics*. https://doi.org/10.5281/zenodo.19117110.

**[W08]** David E Blackwell. *Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime and Its Application to Atmospheric Anomaly Prediction*. https://doi.org/10.5281/zenodo.18240756.

**[W09]** David E Blackwell. *Blackwell Information Metric Unification ODIM U v3 0*. https://doi.org/10.5281/ZENODO.18240974.

**[W10]** David E Blackwell. *The Ontological Decoherence-Information Metric Unified Framework Where Gravity, Time, and the Bent Shape of the World Rise from One Quiet Scalar of Quantum Estrangement*. https://doi.org/10.5281/ZENODO.17930969.

**[W11]** David E Blackwell. *QSTF v1.0 The Quiet Scalar Time Framework Where Proper Time Rises from Estrangement and the Stillness Between Pulses*. https://doi.org/10.5281/ZENODO.18973490.

**[W12]** David E Blackwell. *Observer-Dependent Proper-Time Dilation in Pulsar Timing Arrays v2.0*. https://doi.org/10.5281/ZENODO.19013019.

**[W13]** David E Blackwell. *THE OBSERVER-DEPENDENT INFORMATION METRIC (ODIM) Unifying Quiet Scalar Time, Information-Metric Structure, and Emergent Gravity*. https://doi.org/10.5281/ZENODO.19025713.

**[W14]** David E Blackwell. *The Observer-Dependent Information Framework A Unified Overview of ODIM, QSTF, ODIM-U, and the Hillbilly TOE Foundry*. https://www.academia.edu/165236800/The_Observer_Dependent_Information_Framework_A_Unified_Overview_of_ODIM_QSTF_ODIM_U_and_the_Hillbilly_TOE_Foundry.

**[W15]** David E Blackwell. *Hillbilly TOE Foundry: A Projection-Capacity Framework for Emergent Time and Observer-Dependent Physics*. https://doi.org/10.5281/ZENODO.19198912.

**[W16]** David E Blackwell. *Storm-Chaser Physics: The Blackwell Channel and the Emergence of Room-Temperature Superconductivity*. https://doi.org/10.5281/ZENODO.19227817.

**[W17]** David E Blackwell. *The Boundary Regime: A Geometric Reading of CMS D 0 UPC Data*. https://doi.org/10.5281/ZENODO.19244679.

**[W18]** David E Blackwell. *The Stress-Strain of Spacetime: A Comparative Analysis of Ontological Failure in Observer-Dependent Metrics*. https://doi.org/10.5281/ZENODO.19340277.

**[W19]** David E Blackwell. *Observer-Dependent Information Metrics and Emergent Time in CMS D 0 Production Data*. https://doi.org/10.5281/ZENODO.19393462. Duplicate publication record; see inventory.

**[W20]** David E Blackwell. *The Realization Principle Where Geometry, Time, and Physical Law Are Forged from Capacity and Expansion*. https://doi.org/10.5281/ZENODO.19476487.

**[W21]** David E Blackwell. *The Hybrid Capacity-Expansion Framework for Galactic Dynamics: A Unified Geometric Origin for Dark-Matter Phenomenology*. https://doi.org/10.5281/ZENODO.19503559.

**[W22]** David E Blackwell. *Quiet scalar vehicle bubble engine*. https://doi.org/10.5281/ZENODO.19701159.

**[W23]** David E Blackwell. *Information‑Bubble Peaceful‑Use License (IBPUL‑X.1)*. https://www.academia.edu/165954367/Information_Bubble_Peaceful_Use_License_IBPUL_X_1_.

**[W24]** David E Blackwell. *Holagraph Slab v2.0: Wide-Footprint, Max-Stable Volumetric Light Bowl With Full 3D TIM Solidification and STL Export*. https://doi.org/10.5281/ZENODO.19807411.

**[W25]** David E Blackwell. *Hillbilly Frontier Physics II: Nonlinear Informational Dynamics and the Birth of the Schwarzschild Falloff -A Storm-Chaser's Guide to the Observer-Dependent Universe*. https://doi.org/10.5281/ZENODO.21881077.

**[W26]** David E Blackwell. *Hillbilly Frontier Physics III: Dynamic Informational Geometry and the Moving Storm A Storm-Chaser's Guide to Time-Dependent Observer Geometry*. https://doi.org/10.5281/zenodo.21973023.

**[W27]** David E Blackwell. *The Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime from a Relative Entropy Action 12/14/2025*. https://doi.org/10.5281/zenodo.18766134. Duplicate publication record; see inventory. Retrieved PDF is the W09 v3.0 text despite its v1.2 catalog title.

**[W28]** David E Blackwell. *Blackwell Information-Metric Unification (ODIM-U v1.2): Observer-Driven Informational Emergence of Spacetime from a Relative Entropy Action and Its Application to Entropic Foundations for Advanced Weather and Atmospheric Anomaly Prediction in the Ashley Dawn Core*. https://www.academia.edu/145997056/Math_2_5_. Catalog label: “Math 2 5-”; title restored from the uploaded PDF title page.

**[W29]** David E Blackwell. *Hillbilly Frontier Physics and the Realized Solar Metric: A Capacity-Expansion Derivation of Mercury's Orbit*. https://doi.org/10.5281/zenodo.21877361.

### Primary CMS data sources

**[C1]** CMS Collaboration. *Measurement of D⁰ Meson Photoproduction in Ultraperipheral Heavy Ion Collisions*. Physical Review Letters 136, 122303 (2026). https://doi.org/10.1103/lckg-sdh9. CMS-HIN-24-003; https://arxiv.org/abs/2509.08626.

**[C2]** CMS Collaboration. HEPData version 1, Tables 2–4. https://doi.org/10.17182/hepdata.156822.v1. Primary identity/data provenance verified in the preceding CMS repair audit.
