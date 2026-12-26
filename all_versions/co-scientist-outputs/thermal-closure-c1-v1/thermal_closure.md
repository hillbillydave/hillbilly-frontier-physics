# Unified Frontier framework: C1 two-level thermal benchmark

**18 November 2026 · v1 · Technical module in the consolidated program, not a separate physical theory**

## Checkpoint result

The user-selected reference test system is a two-level Hamiltonian, its thermal reference and the signed modular-energy closure. Its state geometry, closure coordinate and modular derivatives can be computed exactly. We also prove a **conditional Matter–State Excitation Theorem T1** for an explicitly specified open-system toy dynamics: a diagonal source perturbation excites the signed population coordinate, while transverse coherence directions decay.

The source-to-Hamiltonian coupling in T1 is an additional assumption, not a consequence of the thermal state. The theorem is therefore not yet the requested source-derived information-to-gravity result. No curvature coupling F(φ), scalar gravitational action, spatial Yukawa field or complete metric response has been derived from this benchmark.

A substantive finding is that the reference protocol matters. A fixed baseline reference gives a nonzero equilibrium contrast under a static drive. A reference that follows the driven thermal Hamiltonian gives zero contrast at equilibrium. Selecting one merely to retain a desired gravitational signal would not close the physical problem.

Earlier manuscripts, gravity-v1 derivations, original sources and reserved observational data are unchanged.

## 1. Adopted system and domain

Use natural units ℏ = k_B = c = 1. Write the thermal inverse temperature as β_T, to distinguish it from the earlier gravitational coupling β. Set

$$
H_0=E_0P_1,\qquad P_1=|1\rangle\langle1|,\qquad
K_0=\theta_0P_1,\qquad \theta_0=\beta_TE_0>0,
$$

$$
\sigma_0=\operatorname{diag}(p_0,q_0),\qquad
q_0=\frac1{1+e^{\theta_0}},\quad p_0=1-q_0,\quad s_0=\sqrt{p_0q_0}.
$$

E₀ and β_T are finite, positive parameters; no measured values are inferred. An additive multiple of the identity in K₀ changes neither σ₀ nor the centered observable. The general nearby state, including the directions that a scalar projection would discard, is

$$
\rho=\begin{pmatrix}1-q&c\\c^*&q\end{pmatrix},\qquad
0<q<1,\quad |c|^2<q(1-q).
$$

The strict inequalities keep the state full rank and the differential geometry regular. A thermal reference is an equilibrium reference, not automatically an empty, Lorentz-invariant gravitational vacuum. Its bath and apparatus have physical properties and potentially stress-energy; they are not included as a self-gravitating source here.

## 2. Exact signed closure and tangent decomposition

The centered modular observable and variance are

$$
A_0=\theta_0\operatorname{diag}(-q_0,p_0),\qquad
v_0=\operatorname{Tr}(\sigma_0 A_0^2)=\theta_0^2p_0q_0.
$$

Consequently the adopted closure reduces exactly to

$$
\boxed{\phi=\frac{\operatorname{Tr}[(\rho-\sigma_0)A_0]}{\sqrt{v_0}}
=\frac{q-q_0}{s_0}.}
$$

It is smooth, signed and first order in the population departure. It is insensitive to c, which is why transverse dynamics must be checked rather than inferred. Its population domain is

$$
-\sqrt{q_0/p_0}<\phi<\sqrt{p_0/q_0},\qquad q=q_0+s_0\phi.
$$

The normalized tangent is n = diag(−s₀,s₀). It is traceless and has unit BKM norm. Define

$$
\ell_0=\frac{\log p_0-\log q_0}{p_0-q_0}
=\frac{\theta_0}{\tanh(\theta_0/2)}>0.
$$

For a general traceless Hermitian perturbation X with population component δq and coherence component δc,

$$
g_{\sigma_0}(X,X)=\frac{(\delta q)^2}{p_0q_0}+2\ell_0|\delta c|^2.
$$

Thus ξ₁ = √(2ℓ₀) Re c and ξ₂ = √(2ℓ₀) Im c give orthonormal tangent components alongside φ, and

$$
D(\rho\Vert\sigma_0)=\frac12(\phi^2+\xi_1^2+\xi_2^2)+O(\|\rho-\sigma_0\|^3).
$$

These are normalized tangent coordinates, not a claim that the affine population chart is globally Riemannian-normal. The metric has a regular limit as θ₀ approaches zero, but the normalized K-based construction itself is 0/0 at θ₀ = 0. Retaining an external Hamiltonian direction at infinite temperature would supply extra structure; no such extension is assumed.

## 3. Exact entropy, metric and free-energy identity

### 3.1. Relative entropy including coherence

Let R_B = √[(1−2q)² + 4|c|²] and r_± = (1±R_B)/2. Then

$$
D(\rho\Vert\sigma_0)=r_+\log r_++r_-\log r_-
-(1-q)\log p_0-q\log q_0.
$$

This is exact on the stated full-rank domain. It shows explicitly that two states with the same φ can have different relative entropy because their coherences differ.

For c = 0, the expression becomes

$$
D_{\rm diag}(\phi)
=(p_0-s_0\phi)\log\left(1-\frac{s_0\phi}{p_0}\right)
+(q_0+s_0\phi)\log\left(1+\frac{s_0\phi}{q_0}\right),
$$

with expansion

$$
D_{\rm diag}=\frac12\phi^2
+\frac{q_0-p_0}{6s_0}\phi^3
+\frac{p_0^3+q_0^3}{12p_0q_0}\phi^4+O(\phi^5).
$$

### 3.2. Metric away from the reference

The exact BKM metric is g_ρ(X,Y) = Tr[X L_ρ(Y)]. In an eigenbasis of ρ, its logarithmic-derivative coefficients are

$$
L_{ij}=\begin{cases}
1/r_i,&i=j,\\
(\log r_i-\log r_j)/(r_i-r_j),&r_i\ne r_j,
\end{cases}
$$

with the continuous coincident-eigenvalue limit understood, and g_ρ(X,Y) = Σ_ij L_ij X_ij Y_ji. This provides the full coherent-state metric, not only its diagonal restriction.

Along the population family,

$$
g_{\phi\phi}(\phi)=\frac{p_0q_0}{(q_0+s_0\phi)(p_0-s_0\phi)}.
$$

A unit-arclength population coordinate is w = 2[arcsin√q − arcsin√q₀]. Introducing w is a coordinate change, not a new gravitational degree of freedom.

### 3.3. Thermodynamic meaning, without a gravitational identification

For the reference Hamiltonian, define the per-system free energy F₀(ρ) = Tr(ρH₀) − β_T⁻¹S(ρ). Direct substitution gives

$$
D(\rho\Vert\sigma_0)=\beta_T[\mathcal F_0(\rho)-\mathcal F_0(\sigma_0)].
$$

This identity is exact, including coherent states. It supplies an energy interpretation relative to H₀ and β_T. It does not specify a continuum number density, bath stress tensor, Lorentzian kinetic action or a coupling to curvature. If the actual Hamiltonian changes, this remains a reference-H₀ free-energy contrast, not automatically the excess free energy relative to the new Hamiltonian.

## 4. Exact modular and metric-response formulas

For a fixed identification of the internal two-level space,

$$
\delta\sigma=-\Omega_\sigma\left(\delta K-\operatorname{Tr}(\sigma\delta K)I\right),\qquad
\Omega_\sigma(B)=\int_0^1\sigma^sB\sigma^{1-s}ds.
$$

This expression permits noncommuting perturbations of K. The verifier compares it with finite differences of the normalized matrix exponential.

When the energy projector is fixed and only θ₀ varies, the adopted closure has the exact variation

$$
\boxed{\delta\phi=\frac{\delta q}{s_0}
+\left[s_0+\frac12(p_0-q_0)\phi\right]\delta\theta_0.}
$$

For the entropy,

$$
\delta D=\operatorname{Tr}[\delta\rho(\log\rho-\log\sigma_0)]
+(q-q_0)\delta\theta_0.
$$

The first formula becomes δφ = δq/s₀ + s₀δθ₀ at equilibrium, while δD vanishes to first order there. The signed coordinate therefore avoids the old first-order obstruction without taking a nondifferentiable square root.

For general K variations, with A = K−Tr(σK)I and v = Tr(σA²),

$$
\delta\phi=\frac{\operatorname{Tr}[(\delta\rho-\delta\sigma)A]
+\operatorname{Tr}[(\rho-\sigma)\delta K]}{\sqrt v}
-\frac{\phi}{2v}\delta v,
$$

$$
\delta v=\operatorname{Tr}(\delta\sigma A^2)
+\operatorname{Tr}[\sigma(A\delta K+\delta K A)].
$$

These relations are computable algebra. They do not determine δq/δg, δθ₀/δg or a change in the physical energy projector. In particular,

$$
\frac{\delta\phi(x)}{\delta g^{ab}(y)}
=\frac1{s_0}\frac{\delta q(x)}{\delta g^{ab}(y)}
+\left[s_0+\frac12(p_0-q_0)\phi\right]
\frac{\delta\theta_0(x)}{\delta g^{ab}(y)}
$$

holds only within the fixed-projector model. Off-shell metric variation at fixed independent states/controls and on-shell induced state response are different operations. One cannot substitute a retarded response into a conservative action and assume their equivalence.

## 5. Conditional Matter–State Excitation Theorem T1

### 5.1. Additional dynamics D1: explicit assumptions

The thermal benchmark alone does not give a map from T_ab to ρ. For an existence test, make the following **additional toy-model assumptions**, not new physical laws:

A specified material worldline has unit four-velocity U^a and proper time s. A prescribed driving matter-stress perturbation defines the scalar

$$
J(s)=\frac{\Delta T_{ab}(s)U^aU^b}{\Lambda^4},\qquad
\theta_J(s)=\theta_0+g_JJ(s),\qquad E_J=\theta_J/\beta_T.
$$

Λ is an input energy scale and g_J an input dimensionless coupling. Restrict θ_J > 0. The source stress, material flow and their relation to a matter action are not derived here. The time s is a prescribed proper-time parameter, not an emergent QSTF clock.

Use a fixed baseline reference σ₀ and the driven Hamiltonian H_J = E_JP₁. Let

$$
q_J=\frac1{1+e^{\theta_J}},\quad
\Gamma_\uparrow=\Gamma q_J,\quad
\Gamma_\downarrow=\Gamma(1-q_J),\quad
\Gamma>0,\quad\gamma_d\ge0.
$$

The master equation is

$$
\frac{d\rho}{ds}=-i[H_J,\rho]
+\Gamma_\downarrow\mathcal D[|0\rangle\langle1|]\rho
+\Gamma_\uparrow\mathcal D[|1\rangle\langle0|]\rho
+\frac{\gamma_d}{2}(\sigma_z\rho\sigma_z-\rho),
$$

where D[L]ρ = LρL† − {L†L,ρ}/2. There is no transverse source term. Rates and the clock are taken as specified model data. This is an open probe/bath model, not a closed gravitational matter system.

### 5.2. Statement and derivation

Under D1, population and coherence obey exactly

$$
\frac{dq}{ds}=-\Gamma(q-q_J),\qquad
\frac{dc}{ds}=\left(iE_J-\frac\Gamma2-\gamma_d\right)c.
$$

For an arbitrary prescribed history J and constant Γ,

$$
q(s)=e^{-\Gamma(s-s_i)}q(s_i)
+\Gamma\int_{s_i}^s e^{-\Gamma(s-v)}q_J(v)\,dv,
$$

$$
c(s)=c(s_i)\exp\left[i\int_{s_i}^s E_J(v)dv
-\left(\frac\Gamma2+\gamma_d\right)(s-s_i)\right].
$$

The population is a positive weighted mixture of valid populations. The diagonal state submanifold is invariant: c(s_i) = 0 implies c(s) = 0 for all subsequent times.

The transverse reference-Fisher norm obeys

$$
\xi_1^2(s)+\xi_2^2(s)
=e^{-(\Gamma+2\gamma_d)(s-s_i)}
[\xi_1^2(s_i)+\xi_2^2(s_i)].
$$

Thus the selected response direction is consistently excited and coherence directions are controlled **within this declared dynamics**. This is a reference-Fisher-norm statement, not unconditional monotonicity of D relative to a fixed reference during driving. A transverse Hamiltonian or noise coupling would require a new analysis.

For completeness, the constant-source finite-time channel is completely positive and trace preserving. Write λ = exp(−ΓΔs) and d = exp(−γ_dΔs). Its Choi matrix has two nonnegative isolated diagonal entries q_J(1−λ), (1−q_J)(1−λ). The determinant of its remaining 2×2 block is

$$
\lambda(1-d^2)+q_J(1-q_J)(1-\lambda)^2\ge0.
$$

The block diagonals are nonnegative, establishing positivity. Prescribed time-dependent driving is obtained from compositions/limits of these channels. Synthetic tests independently compare the channel with the matrix exponential of its generator.

### 5.3. First-order matter excitation

For small J about the reference,

$$
q_J=q_0-s_0^2g_JJ+O(J^2),
$$

so the closure satisfies

$$
\boxed{\frac{d\phi}{ds}+\Gamma\phi
=-\Gamma s_0g_JJ+O(J^2).}
$$

If g_J ≠ 0 and the source has a nonzero projection onto ΔT_ab U^aU^b, this gives a nontrivial first-order response. In Fourier convention exp(−iωs),

$$
\chi_{\phi J}(\omega)=-\frac{\Gamma s_0g_J}{\Gamma-i\omega}.
$$

This is a retarded relaxation susceptibility. The source coupling g_J and projection through U^a were assumptions. The theorem shows their consequences, not that information geometry uniquely selected them.

At constant J,

$$
\phi_{\rm ss}=\frac{q_J-q_0}{s_0}
=-s_0g_JJ+O(J^2).
$$

This is a nonzero contrast relative to the original equilibrium; it is not proof of an additional gravitational charge.

## 6. The reference-following countercase

Suppose instead that the reference is always the actual driven Gibbs state σ_J = diag(1−q_J,q_J), with modular generator θ_JP₁. Then

$$
\phi_{\rm inst}=\frac{q-q_J}{\sqrt{q_J(1-q_J)}}.
$$

For every constant source, relaxation takes q to q_J, so φ_inst tends to zero. At first order,

$$
\phi_{\rm inst}=\phi_{\rm fixed}+s_0g_JJ,
\qquad
\frac{d\phi_{\rm inst}}{ds}+\Gamma\phi_{\rm inst}
=s_0g_J\frac{dJ}{ds}.
$$

The instantaneous-reference coordinate measures transient lag rather than a persistent static-source contrast. Both reference protocols are mathematically meaningful, but they are different models of what the scalar means. The selection must follow a physical reference prescription rather than the desired gravity outcome.

## 7. What the metric response still requires

With the fixed-reference protocol, T1 supplies a retarded response to J. It does not yet supply the full metric functional derivative. Even the source varies as

$$
\delta J=\Lambda^{-4}\left[U^aU^b\delta\Delta T_{ab}
+2\Delta T_{ab}U^a\delta U^b\right]
$$

when Λ is held fixed. A matter action must determine δT, δU and their metric dependence. Changes in worldline, proper-time history, rate Γ, temperature, gap and internal frame may also contribute. These cannot be inferred from the local value of T_ab alone.

The probe energy balance illustrates the omitted bath/work sector:

$$
\frac{d}{ds}\langle H_J\rangle
=E_J\frac{dq}{ds}+q\frac{dE_J}{ds}.
$$

The first term exchanges heat with the bath and the second is driving work. A self-consistent gravity derivation needs the stress tensors of the matter, probe and bath and their combined conservation. Prescribing the source and bath does not establish that closure.

## 8. Consequences for the unified gravity program

The benchmark completes the exact finite-state geometry and exhibits a smooth state-derived scalar. T1 supplies a conditional existence example for state excitation with controlled transverse modes. It is not the unconditional Matter–State Excitation Theorem proposed for the physical framework.

In particular, the relaxation equation has no spatial propagation law and is not the covariant second-order wave equation used in the earlier scalar–tensor branch. Its susceptibility does not produce a Yukawa exterior field. A positive information metric alone also does not choose a Lorentzian kinetic coefficient or an FR coupling.

To advance to gravity, the next derivation must provide a physical matter/state/bath model, determine the reference protocol from it, and obtain a consistent effective spacetime action or response equations. The functions F(φ), Z(φ) and V(φ), their units and their normalization must be obtained or openly postulated. If the earlier linear F is postulated, it remains an effective gravity assumption, not a result of the qubit geometry. The earlier healthy-background criteria and mass-normalized potentials can be reused only after equivalence to their assumptions is established.

| Milestone | Current status |
|---|---|
| Two-level thermal system as program reference test | Adopted at the user's request |
| Exact signed closure and full local information geometry | Derived on the stated finite/full-rank domain |
| Exact modular/Gibbs first response | Derived; noncommuting numerical checks pass |
| Source excitation and transverse control | Proven conditional on D1's source coupling and bath dynamics |
| Unique physical T_ab → ρ law | Not derived |
| Complete metric/state/bath response and conservation | Open |
| State-induced F(φ)R and gravitational kinetic action | Open |
| New weak-field/gravity prediction from this benchmark | Not established |

## 9. Verification and provenance

The accompanying verifier passes **40 named algebraic and synthetic numerical checks**. The full coherent relative entropy agrees with direct matrix-log evaluation to maximum absolute discrepancy 8.9×10⁻¹⁶ on the recorded sample grid. Numerical derivative tolerances are reported separately; they are not all machine-precision identities. Sampled complete positivity is supplemented by the analytic Choi argument above. These checks are not independent observations, physical validation or a proof-assistant-certified theorem.

The exact fixture θ₀ = log 3 gives q₀ = 1/4 and

$$
D_{\rm diag}=\frac12\phi^2-\frac{\sqrt3}{9}\phi^3
+\frac7{36}\phi^4+O(\phi^5).
$$

It is a software fixture, not a chosen physical temperature, gap or fitted gravitational constant. Numerical tests use seed 20261118 and five finite reference gaps, including coherent states and noncommuting modular perturbations.

From the workspace root, run:

```bash
python3 co-scientist-outputs/thermal-closure-c1-v1/verify_thermal_closure.py
```

`benchmark_spec.json` distinguishes the user-selected reference model from additional D1 assumptions. `verification_results.json` records every check, tolerances, numerical errors, versions and hashes. All calculations use synthetic states only; no reserved pulsar measurement files or observed gravity data were accessed.
