# Hillbilly Frontier gravity derivation: original-action checkpoint

**17 November 2026 · v1 · Separate technical note; earlier manuscripts unchanged**

## Result and scope

The original ODIM-U v3.5 gravitational action supports an explicit **conditional scalar–tensor weak-field calculation**, rather than an automatic derivation of the Schwarzschild metric. Once a conventional matter action and the physical metric are specified, its source fixes the exterior amplitudes through a Green-function solution. In the independent-scalar branch developed below, a nonzero entropy–curvature coupling generically produces a Yukawa correction and two different metric potentials.

This is a mathematical result about a specified branch of the written action. It is **not yet the gravity derivation of the full informational framework**. The original identification of the scalar with relative entropy, the metric dependence of the modular reference, the Fisher sector and the matter/clock coupling are not closed by the source manuscript. In particular, substituting relative entropy back into the action can change the leading-order calculation. That issue is isolated below rather than omitted.

The work here starts from the original nonminimal terms, not the minimal replacement action in the synthesis paper. No Schwarzschild spatial metric, capacity-ratio lapse, empirical gravitational fit or pulsar measurements have been inserted.

**Status convention:** A = verified mathematical identity within stated assumptions; B = declared model/branch assumption; C = unresolved physical identification or derivation; D = a specified earlier assertion not supported by its written equations. An A result conditional on B is not physical validation.

## 1. Source, conventions and the exact starting point

The source is the selected 20-page local ODIM-U v3.5 PDF, `.academia-profile/pdfs/academia-164986777.pdf`, associated in the corpus register with DOI 10.5281/zenodo.17930969. Its SHA-256 is `aea5a62a124052d1d0562bf34b4e5210ff366214ba9745fca6662ef430691991`. All 20 text pages were read for this checkpoint, with images of pages 6–7 checked for the action and printed equations. This is not a new independent verification of the DOI/version association or a complete scientific audit of every assertion.

Use signature (−,+,+,+), units c = ℏ = 1 and

$$
R_{ab}=\partial_c\Gamma^c_{ab}-\partial_b\Gamma^c_{ac}
+\Gamma^c_{cd}\Gamma^d_{ab}-\Gamma^c_{bd}\Gamma^d_{ac}.
$$

The original bulk Lagrangian on page 6 is

$$
\mathcal L_0=\frac{R}{16\pi G_b}
+\alpha X-V(\phi)+\beta\phi R
+\gamma R^{ab}\nabla_a\phi\nabla_b\phi
+\lambda_1g^{ab}\mathcal F^{\rm cl}_{ab}
+\lambda_2g^{ab}\mathcal F^{\rm q}_{ab},
\qquad X=g^{ab}\nabla_a\phi\nabla_b\phi.
$$

Here G_b is the original action's bare gravitational constant; it is not presumed equal to every measured effective Newton constant. Define, without changing that action,

$$
F(\phi)=\frac{1}{8\pi G_b}+2\beta\phi,
\qquad Z=-2\alpha.
$$

Then its first four scalar/gravity terms are FR/2 − ZX/2 − V, with the original γ and Fisher terms retained. This rewriting is A; it is not a choice to replace the original kinetic sign.

Since φ is dimensionless if it is relative entropy, F, Z, α, β have mass-squared units, V has mass-four units and γ is dimensionless. For dimensionless statistical parameters the pulled-back Fisher tensors have mass-squared units and λ₁, λ₂ have mass-squared units. The coefficient printed as m² in V = m²φ² + λφ⁴ must therefore have mass-four units in this normalization. It is not directly the squared mass of a canonically normalized particle.

### What must be added to speak about a mass source

The displayed source action does not contain an explicit ordinary-matter action. For the **conditional calculation only**, append

$$
S_m[g,\psi],\qquad
T_{ab}=-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{ab}}.
$$

Minimal coupling of matter and clocks to g is a B assumption. It is not equivalent to coupling them to the separate information metric g + η₁F_cl + η₂F_q. The source does not supply the complete matter action that decides between these possibilities. No author approval of that choice is inferred.

## 2. Bulk variations of the nonminimal parent action

Initially vary φ independently. First hold the Fisher covariant components independent of g and φ; their missing functional responses will be restored as an explicitly unresolved sector. Variations have compact support, so the following are bulk equations, not a completed finite-boundary variational principle.

### 2.1. Scalar equation

For constant α, β and γ, direct integration by parts gives

$$
\mathcal E_\phi
=-2\alpha\Box\phi-V'(\phi)+\beta R
-2\gamma\nabla_a(R^{ab}\nabla_b\phi)=0.
$$

Equivalently,

$$
Z\Box\phi-V'+\frac12F'R
-2\gamma\nabla_a(R^{ab}\nabla_b\phi)=0.
$$

This equation is A for the stated independent-scalar variation. Additional explicit or implicit Fisher dependence on φ contributes its Euler derivative; it has not been proved absent in the original composite model.

The signs and relative factors do not reproduce the scalar equation printed on page 7. The discrepancy is not cured by multiplying the entire printed equation by one constant. One must vary the action as written, or explicitly amend that action; choosing favorable signs separately is not a derivation.

### 2.2. Metric variation of the γ term

Define v_a = ∇_aφ, P_ab = v_a v_b and I = R_ab v^a v^b. Write

$$
\delta\int d^4x\sqrt{-g}\,I
=\int d^4x\sqrt{-g}\,Q_{ab}\,\delta g^{ab}
$$

up to the compact-support boundary terms. The derivative-ordered expression is

$$
Q_{ab}=-\frac12g_{ab}I
+R_{ca}v_bv^c+R_{cb}v_av^c
+\frac12\Box P_{ab}
+\frac12g_{ab}\nabla_c\nabla_d P^{cd}
-\nabla_c\nabla_{(a}P_{b)}{}^c.
$$

The ordering of the covariant derivatives is part of the formula. Commuting them requires the corresponding curvature terms. Parentheses denote symmetrization with factor 1/2.

One way to obtain this is to separate determinant and raised-gradient variations from P^{ab}δR_ab, then integrate the Palatini variation twice by parts. The two inverse metrics in v^a v^b produce the two Ricci/gradient terms. Dropping either is not allowed.

The accompanying verifier compares this formula with independently formed reduced Euler derivatives on

$$
ds^2=-e^{2A(x)}dt^2+e^{2B(x)}dx^2+e^{2C(x)}(dy^2+dz^2),\qquad\phi=\phi(x),
$$

for arbitrary functions A, B, C and φ. Time, longitudinal and transverse variations agree. It also checks the scalar variation and the diffeomorphism identity

$$
2\nabla^aQ_{ab}+\mathcal E^{(\gamma=1)}_\phi\nabla_b\phi=0.
$$

Here E_φ^(γ=1) = −2∇_a(R^{ab}∇_bφ) is the scalar Euler derivative of I alone, not of the complete action. These are independent symbolic checks on a nontrivial metric family, not proof-assistant certification on every manifold. The explicit Q expression supplies a previously unexpanded term; it does not establish a healthy full nonlinear degree-of-freedom count.

### 2.3. Metric equation and the Fisher restriction

For independently held covariant Fisher tensors, set

$$
\mathcal T^{F}_{ab}
=-2\sum_{i=1}^2\lambda_i
\left(\mathcal F^i_{ab}-\frac12g_{ab}g^{cd}\mathcal F^i_{cd}\right).
$$

The bulk metric equation is

$$
FG_{ab}+(g_{ab}\Box-\nabla_a\nabla_b)F
=T_{ab}+Z\left(v_av_b-\frac12g_{ab}X\right)
-g_{ab}V-2\gamma Q_{ab}+\mathcal T^{F}_{ab}.
$$

Independent reduced-action variations also check the scalar equation and all three metric components for FR/2 + αX − V, with an arbitrary potential V(φ), separately from γ. These checks cover the potential sign and the relative normalizations in the parent-sector equations.

The action's factor F = (8πG_b)⁻¹ + 2βφ is important: the β terms acquire the matching factor 2 in this normalization. The printed metric equations mix normalizations and potential signs and are not adopted as an alternative starting point.

Even the fixed-covariant-tensor Fisher expression is **not generally traceless in four dimensions**. Its trace is 2Σλ_i g^{ab}F^i_ab. This contradicts the unrestricted traceless description accompanying the source equations.

In the original theory the Fisher tensors are pullbacks built from states, likelihoods and parameter maps. If they depend on the metric, their variation contributes the functional response of F_cd itself, in addition to variation of the explicit g^{cd} contraction. Their state/parameter equations must also be supplied. A held external tensor cannot silently be treated as a closed, conserved dynamical matter sector. Thus the displayed metric equation is a checked parent-sector equation, **not completion of the full joint state/metric/reference variation**.

## 3. A well-specified weak-field branch

Now make the following B assumptions explicitly: matter is minimally coupled to g; φ is an independent effective field; the background is Minkowski with constant φ₀; the Fisher sector has no first-order source; and the solution tends to that background at spatial infinity. Require

$$
V(\phi_0)=0,\qquad V'(\phi_0)=0,\qquad F_0=F(\phi_0)>0.
$$

Let g = η + h and φ = φ₀ + ϕ, with both perturbations first order. Define F₁ = F′(φ₀), Z₀ = Z and V₂ = V″(φ₀). The linearized equations are

$$
F_0G^{(1)}_{ab}+F_1(\eta_{ab}\Box-\partial_a\partial_b)\varphi=T_{ab},
$$

$$
Z_0\Box\varphi-V_2\varphi+\frac12F_1R^{(1)}=0.
$$

The γ interaction starts at cubic action order on this particular background: curvature is first order and each scalar gradient is first order. It therefore contributes no linearized equation here. This is not a statement about curved backgrounds or backgrounds with scalar gradients.

Tracing the metric equation and eliminating R^(1) gives

$$
D\Box\varphi-V_2\varphi=\frac{F_1}{2F_0}T,
\qquad D=Z_0+\frac{3F_1^2}{2F_0}.
$$

The second term in D is kinetic mixing with the metric. It cannot be omitted when diagnosing the scalar mode. The background spin-2/scalar conditions are

$$
F_0>0,\qquad D>0,\qquad \mu^2=\frac{V_2}{D}\ge0.
$$

These test the flat constant-background quadratic sector only. They are not a proof of full nonlinear stability or freedom from additional modes in the γ theory. The D = 0 branch is degenerate and is not covered by the division used below.

For the original normalization,

$$
D=-2\alpha+\frac{6\beta^2}{F_0}.
$$

Consequently α > 0 by itself does not prove positive kinetic energy. With mixing, a negative bare Z can sometimes yield D > 0; it is also incorrect to infer a ghost in every coupled branch merely from that bare sign. The verifier contains examples of both signs of D with α > 0.

## 4. A source-normalized exterior solution, not a prescribed metric

For a static nonrelativistic source, T ≈ −ρ, where ρ is the physical energy density in these units and

$$
M=\int d^3x\,\rho.
$$

Thus

$$
(\nabla^2-\mu^2)\varphi=-\frac{F_1}{2F_0D}\rho.
$$

The asymptotically decaying Green solution is

$$
\varphi(\mathbf x)=\frac{F_1}{8\pi F_0D}
\int d^3x'\,\frac{\rho(\mathbf x')e^{-\mu|\mathbf x-\mathbf x'|}}{|\mathbf x-\mathbf x'|}.
$$

For the point-source Green function this becomes

$$
\varphi(r)=\frac{F_1M}{8\pi F_0D}\frac{e^{-\mu r}}r.
$$

The point source is an idealized distributional normalization, not a claim that the weak-field expansion remains valid arbitrarily near its singular origin. An extended-source result follows below.

Define the two potentials by

$$
ds^2=-(1+2\Phi)dt^2+(1-2\Psi)d\mathbf x^2.
$$

The linearized 00 equation and spatial constraint imply

$$
2F_0\nabla^2\Psi-F_1\nabla^2\varphi=\rho,
\qquad \Psi-\Phi=\frac{F_1}{F_0}\varphi.
$$

Integrating with the prescribed source and asymptotic condition gives

$$
\Phi(r)=-\frac{G_0M}{r}\left(1+a_s e^{-\mu r}\right),
\qquad
\Psi(r)=-\frac{G_0M}{r}\left(1-a_s e^{-\mu r}\right),
$$

$$
G_0=\frac1{8\pi F_0},\qquad
a_s=\frac{F_1^2}{2F_0D}.
$$

For the original constants, a_s = β²/(3β² − αF₀) when the denominator is nonzero. On the healthy branch a_s ≥ 0. If F₁ = 0 the direct scalar source vanishes and the ordinary linear GR potentials are recovered with the stated boundary conditions.

This is a genuine conditional source normalization: M is the integral of the density in T_ab, and the amplitude follows by solving the equations. No coefficient has been read from a fitted inverse-radius tail or inserted through a chosen lapse. However, **G₀ is inherited from F₀ and the Einstein–Hilbert term already present in the action**. This is not a derivation of gravity or the numerical value of Newton's constant from information alone.

For SI interpretation, the temporal component is restored as g₀₀ = −[1 + 2Φ_SI/c²], with Φ_SI = −G₀M(1 + a_s exp(−μr))/r after the corresponding unit restoration of G₀. No identification of g₀₀ with −Π/E is used.

### 4.1. Finite spherical sources

For spherical density of support R, replace M in the scalar amplitude, but not the ordinary massless metric contribution, by

$$
M_\mu=4\pi\int_0^R dr'\,r'^2\rho(r')
\frac{\sinh(\mu r')}{\mu r'}.
$$

Then the exterior potentials have factors 1 ± a_s(M_μ/M)exp(−μr). For a uniform sphere,

$$
M_\mu=3M\frac{\mu R\cosh(\mu R)-\sinh(\mu R)}{(\mu R)^3}
\longrightarrow M\quad(\mu R\to0).
$$

The scalar charge is therefore not always the point-source mass when the source size is appreciable relative to the range. The Green-function normalization and the uniform-sphere expression are checked independently in the verifier.

### 4.2. Observable distinctions within this branch

For the point source, the radial acceleration is

$$
a_r=-\frac{G_0M}{r^2}\left[1+a_s(1+\mu r)e^{-\mu r}\right].
$$

The extra range derivative matters. A Newton constant inferred from a force experiment at one separation is not automatically G₀. In the massless limit, the potential ratio corresponding to the usual linear post-Newtonian γ is

$$
\gamma_{\rm PPN}=\frac{1-a_s}{1+a_s}.
$$

For nonzero μ, Ψ/Φ varies with separation and should not be treated as one universal constant PPN parameter. At fixed G₀M the leading lensing combination satisfies Φ + Ψ = −2G₀M/r: the explicit scalar correction cancels. This does not imply all measured lensing is unchanged, because dynamical calibration of G and the choice of physical matter metric still matter.

Taking the source mass small does not alone suppress the fractional correction: both the GR and scalar potentials are first order in M. Recovery of the GR relation requires an appropriate coupling/kinetic limit, suppression by the scalar range, or other specified physics—not merely the statement “weak field.” No observational bounds or fits are performed here.

## 5. The unresolved identification φ = D(ρ∥σ)

The independent-scalar solution cannot simply be labeled a solution of the composite entropy theory. If φ is substituted as a functional of the metric and states, the chain rule contributes to every corresponding variation. Schematically,

$$
\frac{\delta S_{\rm composite}}{\delta q}
=\left.\frac{\delta S_{\rm parent}}{\delta q}\right|_\phi
+\int d^4y\,\frac{\delta S_{\rm parent}}{\delta\phi(y)}
\frac{\delta D(y)}{\delta q},
$$

where q may be a state variable or the metric, and the first term includes the relevant Fisher dependencies. The metric dependence of the modular reference and local algebra cannot be discarded by calling D a scalar.

An equivalent bookkeeping device is an auxiliary constrained action

$$
S_{\rm parent}+\int d^4x\sqrt{-g}\,\chi[\phi-D(\rho\Vert\sigma)].
$$

It gives φ = D and E_φ + χ = 0. It does **not** automatically give E_φ = 0. The states, the metric and the modular reference receive χ-dependent equations. Varying a freely chosen scalar is therefore an additional effective-model assumption unless equivalence to the composite problem is demonstrated.

For finite-dimensional full-rank density operators,

$$
\delta D=\operatorname{Tr}\{\delta\rho(\log\rho-\log\sigma+I)\}
-\operatorname{Tr}\{\rho\,\mathcal L_\sigma(\delta\sigma)\},
$$

$$
\mathcal L_\sigma(X)=\int_0^\infty ds\,(\sigma+sI)^{-1}X(\sigma+sI)^{-1}.
$$

These expressions, together with trace constraints, specify the entropy part of a state variation. They do not supply the missing matter/state dynamics. If σ = exp(−K)/Tr exp(−K), one must pull the σ variation back through the chosen K; independently varying an arbitrary σ would define a different model. A regulated local-state model or an appropriate algebraic definition is needed before applying finite-matrix traces to a continuum gravitational setting.

### A leading-order obstruction at the entropy vacuum

At a full-rank equal-state background ρ₀ = σ₀, the first variation of relative entropy vanishes for trace-preserving perturbations, including simultaneous changes of both states. In a binary example,

$$
D(p_0+\epsilon a\Vert p_0+\epsilon b)
=\frac{\epsilon^2(a-b)^2}{2p_0(1-p_0)}+O(\epsilon^3).
$$

The verifier checks the absence of a linear term and the displayed quadratic coefficient. Thus φ = D is second order in smooth small state departures about equality, whereas the independent-scalar branch above allowed ϕ to be first order. With the original positive quadratic/quartic potential, the natural zero-entropy vacuum is precisely φ₀ = 0.

This does not prove that the framework has no gravitational solutions. It proves that the perturbation ordering and state-source relation must be supplied. Nonnegativity of relative entropy also restricts admissible scalar profiles; a zero-entropy vacuum does not authorize arbitrary sign-changing independent-field perturbations. If states respond as the square root of the mass-source perturbation, for example, quadratic Fisher stresses can enter at the same leading order as the putative linear scalar response. One cannot simultaneously adopt the independent-scalar solution and assume those Fisher contributions vanish without checking that ordering.

This is the next central closure problem, not a minor correction to the exterior coefficient.

## 6. What has and has not been achieved

| Item | Checkpoint status |
|---|---|
| Exact rewriting of the original nonminimal bulk action | A |
| Independent-scalar bulk variation, including the γ scalar term | A under the declared variable choice |
| Explicit derivative-ordered γ metric variation | Analytically derived; independent symbolic checks on an arbitrary-function metric family pass |
| Full Fisher metric/state functional response | C |
| Original joint metric/state/modular-reference variation | C; not completed |
| Linear weak-field equations and kinetic mixing | A conditional on Section 3's B assumptions |
| Mass-normalized point/finite-source exterior solution | A within that branch; not a physical measurement |
| Recovery of a pure Schwarzschild exterior in the general original model | Not established; generic branch has a scalar correction |
| Prediction of Newton's constant from information | C; original Einstein–Hilbert normalization remains an input |
| Generic nonlinear stability, energy conditions and extra-mode count | C; flat-background conditions are insufficient |
| Emergence of g₀₀ = −Π/E or QSTF physical proper time | C; neither was assumed or derived |

The accompanying run passes **31 named checks**. Those checks include counterexamples to unrestricted positivity claims; their passing does not validate those earlier claims. They are formal consistency tests, not observations, a complete nonlinear stability analysis or an independent review.

## 7. Priority from here

The gravity track is now the primary research priority; QSTF confirmation and new applications are not substituted for it. To continue the original informational framework rather than merely adopt a scalar–tensor effective model, the next specification must identify:

1. The physical matter fields and which metric their clocks, trajectories and stress tensor couple to.
2. The concrete local quantum state, reference construction and parameter maps associated with one physical source.
3. The state dynamics or variational constraints that determine their response to that source.
4. The resulting Fisher and modular metric variations and a consistent perturbation ordering near the chosen vacuum.

With these definitions, one can solve the constrained system and decide whether the conditional potentials survive, change or disappear. Only then should the capacity-ratio lapse be compared with the derived physical metric. Matching it afterward would be an additional result to prove, not a premise.

**Bottom line:** the original action has now yielded a checked, source-normalized conditional gravity branch and an explicit account of why that branch is not yet the full information-to-gravity derivation. The next problem is the matter–state–reference closure.

## Reproduction and preservation

From the workspace root:

```bash
python3 co-scientist-outputs/gravity-derivation-v1/verify_gravity.py
```

The script uses SymPy and writes `verification_results.json`. It reads no observational arrays or reserved cohort measurement files. It records the original PDF hash, conventions, symbolic expressions and individual checks. It independently derives the curvature of its test metric, varies its reduced γ action and compares the covariant result before checking the linear solutions.

No original PDF, prior synthesis, full-paper format, frozen QSTF source or cohort declaration was modified. This is a new versioned checkpoint, not a silent claim that the earlier paper's open derivations were already complete.
