# Source-dependent thermal rates: a responsive many-state T3 benchmark

**18 November 2026 · v1 · Exact observable theorem and a certified state-reduction regime**

## Outcome

The source-dependent family succeeds at nonzero source response and exact observable closure. Its adjoint observable is **exactly affine in K**, not merely approximately affine. State reduction is more selective:

- The inherited three-level source operator M = diag(0,0.3,−0.2) produces a nonzero scalar signal, but its weak-static-source entropy ratio tends to approximately **48.778**, far above the illustrative 1% threshold.
- The energy-aligned choice M = H admits a **rigorous uniform relative-entropy certificate** for a specified weak one-sided source domain and initial-state family. The certificate covers arbitrary source histories within that domain, not only the numerical examples.

This is a conditional, matter-responsive open-system benchmark in the sense that J is an imposed source. It is not a microscopic derivation of physical matter coupling, a generally covariant theory or observational validation. No action, Z_eff, V_eff or FR coupling is claimed.

## 1. Model and reference protocol

Keep the bare reference fixed:

$$
K=\beta_T H,\quad \sigma=e^{-K}/Z_0,\quad
\mu_0=\operatorname{Tr}(\sigma K),\quad
v=\operatorname{Tr}[\sigma(K-\mu_0I)^2]>0.
$$

Define H_J = H + g_JJM with H and M diagonal in the same fixed basis. The target and rates are

$$
\pi_J=\frac{e^{-\beta_T H_J}}{Z_J},\qquad
\Gamma_{mn}(J)=\gamma\pi_{J,m},\qquad\gamma>0.
$$

As in the preceding reset benchmark, include all m,n, including diagonal jumps. Then

$$
\boxed{\dot\rho=-i[H_J,\rho]+\gamma(\pi_J\operatorname{Tr}\rho-\rho).}
$$

The rates satisfy instantaneous thermal detailed balance. For constant J, the channel is a convex mixture of unitary evolution and replacement by π_J. Positive time-dependent rates likewise define CPTP propagation by composition/limits. The imposed source and bath are not solved as a closed, energy-conserving matter system.

**π_J is the driven bath target, not a replacement for σ.** Letting the reference follow π_J would change the meaning of the closure and the static contrast.

Diagonal jumps fix the full coherence dynamics to the reset convention. Omitting them changes coherence damping, but does not change the population generator, the adjoint action on K, or trajectories initialized diagonal. The principal observable results and the diagonal-state certificate below therefore do not depend on retaining those extra dephasing jumps.

## 2. Exact adjoint theorem and response law

Let μ_J = Tr(π_J K). Since H_J commutes with K, direct adjoint evaluation gives

$$
\boxed{B_J=\mathcal L_J^\dagger(K)=\gamma(\mu_J I-K).}
$$

Thus the operator-affinity condition holds for every J, every finite N and every diagonal M in this family. Its optimized observable residual constant is zero.

With φ = [Tr(ρK) − μ₀]/√v,

$$
\boxed{\dot\phi=-\gamma\phi+
\frac\gamma{\sqrt v}(\mu_J-\mu_0),\qquad r_\phi=0.}
$$

This is the exact nonlinear source-response equation, valid for all initial density operators, including coherent ones. It does not require closeness to the Gibbs projection manifold. For a prescribed history,

$$
\phi(t)=e^{-\gamma(t-t_0)}\phi(t_0)
+\frac\gamma{\sqrt v}\int_{t_0}^t e^{-\gamma(t-s)}[\mu_{J(s)}-\mu_0]ds.
$$

The scalar has its ordinary one-dimensional dynamical memory of initial data and forcing; eliminating transverse coordinates adds no residual memory term to this observable equation.

If full and reduced scalar equations start with the same φ and receive the same J, their mathematical trajectory difference is exactly zero. Numerical integrator discrepancies are reported separately from this analytic result.

## 3. Nonzero source susceptibility

At small J around the bare reference,

$$
\mu_J=\mu_0-\beta_Tg_J\operatorname{Cov}_\sigma(K,M)J+O(J^2).
$$

For Fourier convention exp(−iωt),

$$
\boxed{\chi_{\phi J}(\omega)=
-\frac{\gamma\beta_Tg_J\operatorname{Cov}_\sigma(K,M)}
{\sqrt v(\gamma-i\omega)}.}
$$

For nonzero β_Tg_J, nonzero linear source response is therefore equivalent to nonzero covariance. The response is not generated merely by the existence of an information metric: the coupling operator M and the source-dependent bath law remain inputs.

### Explicit three-level fixtures

Use H = K = diag(0,1,2) and β_T = g_J = γ = 1. All numerical quantities are dimensionless synthetic fixture values.

| Source operator | Cov_σ(K,M) | Static slope ∂φ_ss/∂J at J = 0 |
|---|---:|---:|
| Inherited M = diag(0,0.3,−0.2) | 0.01386769 | −0.02128698 |
| Energy-aligned M = H | 0.42440454 | −0.65146339 |

Both have nonzero susceptibility. Independent sinusoidal tests with amplitude 0.001 and frequency 0.7 recover the linear transfer function with relative complex errors approximately 1.62 × 10⁻⁷ and 8.82 × 10⁻⁸, respectively. These are synthetic response checks, not observed signals. The transfer function is a small-source result; the scalar ODE above is exact at finite J.

## 4. Why the inherited source fails state reduction

Let ρ_*(φ) be the fixed-modular-energy Gibbs information projection, and set

$$
D(\rho\Vert\sigma)=D_{\rm red}(\phi)+\Delta,
\qquad \Delta=D(\rho\Vert\rho_*(\phi)).
$$

At constant J the state tends to π_J. Write C_KM = Cov_σ(K,M) and V_M = Var_σ(M). A weak-source expansion yields

$$
D_{\rm red}(\phi_{\rm ss})=
\frac{(\beta_Tg_J)^2 C_{KM}^2}{2v}J^2+O(J^3),
$$

$$
\Delta_{\rm ss}=
\frac{(\beta_Tg_J)^2}{2}
\left(V_M-\frac{C_{KM}^2}{v}\right)J^2+O(J^3).
$$

For C_KM ≠ 0,

$$
\boxed{\lim_{J\to0,\ J\ne0}
\frac{\Delta_{\rm ss}}{D_{\rm red}(\phi_{\rm ss})}
=\frac{vV_M}{C_{KM}^2}-1
=\frac{1-r_{KM}^2}{r_{KM}^2},}
$$

where r_KM² = C_KM²/(vV_M) is the squared source/energy correlation in the reference state.

For the inherited M, r_KM² ≈ 0.0200891 and the entropy ratio tends to 48.77815. Only about 2.01% of the leading relative entropy is represented by the selected modular-energy coordinate. Reducing the source amplitude does not repair this ratio: both numerator and denominator shrink quadratically.

A weak-static-source tolerance δ therefore requires, at leading order,

$$
r_{KM}^2\ge\frac1{1+\delta}.
$$

For δ = 0.01, this means at least about 0.990099 squared alignment. This is a condition on the source direction, not merely its amplitude. Static numerical tests at J = ±0.001, ±0.01 and ±0.1 confirm failure of the illustrative 1% state criterion for the inherited coupling.

This negative result does not negate exact observable closure: r_φ remains identically zero. It limits the stronger interpretation that the full driven informational state is adequately represented by one coordinate.

## 5. A uniform positive certificate for aligned sources

The energy-aligned source gives π_J on the retained Gibbs family itself. Exact manifold invariance still does not follow under changing J: a time-dependent reset bath mixes target states from different points on that curve. Nevertheless, the mixture error is controllable.

### General convex-mixture statement

Write F(u) = ρ_*(u), using u for the normalized modular-energy coordinate. Assume:

1. Every driven target is F(u_J) with u_J in [0,a], and the initial state is also on that segment.
2. On the segment, ||F''(u)||_HS ≤ B and every state's minimum eigenvalue is at least μ > 0.
3. D_red''(u) ≥ c > 0.

For diagonal targets and initial state, the exact reset solution is a convex mixture of F(u) values, with weights e⁻ᵞᵗ for the initial state and γe⁻ᵞ⁽ᵗ⁻ˢ⁾ds for the targets. Treat these weights as a probability distribution W_t over u. Linearity of mean K gives

$$
\rho(t)=\mathbb E_{W_t}F(u),\qquad
\phi(t)=\mathbb E_{W_t}u.
$$

Taylor expansion about φ cancels the first-order term after averaging:

$$
\|\rho-F(\phi)\|_{\rm HS}
\le\frac B2\operatorname{Var}_{W_t}(u)
\le\frac B2\phi(a-\phi).
$$

The final inequality follows from u² ≤ au on [0,a]. Uniform full rank persists under convex mixing. The entropy Hessian estimate and the scalar convexity estimate then give

$$
\Delta\le\frac1{2\mu}\|\rho-F(\phi)\|_{\rm HS}^2,
\qquad D_{\rm red}(\phi)\ge\frac c2\phi^2.
$$

Hence, wherever D_red > 0,

$$
\boxed{\frac\Delta{D_{\rm red}}
\le\frac{B^2}{4\mu c}(a-\phi)^2
\le\frac{B^2a^2}{4\mu c}.}
$$

At φ = 0 the nonnegative-support mixture is exactly σ, so Δ = D_red = 0. The inequality Δ ≤ [B²a²/(4μc)]D_red remains meaningful there; the ratio itself is not defined.

This is a state-reduction certificate for the entire assumed source-history domain. It uses amplitude and source-direction control, not an assumed hierarchy of transverse decay rates.

### Explicit three-level operating regime

For M = H, β_T = g_J = 1, the driven target has Gibbs parameter λ_J = −J. Choose

$$
-0.001\le J(t)\le0,\qquad
0\le\lambda_{\rm initial}\le0.001.
$$

Use any prescribed measurable source history in that interval. The corresponding target coordinate lies in [0,a], with a = φ(λ = 0.001) ≈ 0.00065173009.

The curvature bounds established in the preceding three-level module apply:

$$
\mu=0.09003057317,\quad
c=v=0.42440454469,\quad
B=8/v+1\approx19.84993952.
$$

They follow from the Gibbs curve's bounded second derivative, its variance bounds and a uniform lower bound on its probabilities. Convex mixtures preserve the same eigenvalue lower bound. Substitution proves

$$
\boxed{\Delta(t)\le0.0010951\,D_{\rm red}(\phi(t))}
$$

for all times in the model and all sources and initial states in the declared domain. Thus the relative error is bounded by approximately **0.10951%**, below the **illustrative 1% tolerance**. The tolerance is a mathematical benchmark choice, not a calibrated physical accuracy requirement.

This source domain has a nonzero source susceptibility and a maintained fixed reference. It is a conditional many-state case where responsiveness, exact observable closure and certified state control coexist.

The theorem applies to the instantaneous-rate model. It does not establish that a microscopic Markovian bath can follow arbitrarily rapid physical source variations; that validity domain still needs independent justification.

### Numerical illustrations, not the proof

Starting at σ, integrate a constant step, a biased sinusoid and pulses over model time [0,12]. The maximum sampled relative entropy errors are approximately:

| Source | Maximum sampled Δ/D_red |
|---|---:|
| J = −0.001 | 7.82 × 10⁻⁸ |
| J = −0.0005[1 + sin(0.7t)] | 1.98 × 10⁻⁸ |
| Pulses alternating between −0.001 and zero | 8.10 × 10⁻⁸ |

These small grid values do not replace the more conservative all-history certificate. Independent population and scalar integrations agree within the recorded numerical tolerance.

## 6. Why the operating domain cannot be omitted

An aligned source with both signs is outside the one-sided certificate. Under a sign-changing periodic drive, the state can contain a mixture of positive- and negative-contrast Gibbs targets even when their mean contrast crosses zero. Then φ = 0 does not force ρ = σ.

For the explicit probe J(t) = 0.01 cos(0.7t), a late-time scalar zero occurs near t = 65.9467. At that zero, Δ is approximately 8.31 × 10⁻¹² while D_red = 0 analytically. The relative criterion cannot hold there, despite exact observable closure and a small absolute state error.

This is not a claim that sign-changing sources always invalidate useful scalar prediction. It shows that a uniform relative state-reconstruction certificate needs its own domain or a suitable absolute-error convention near scalar zeros. Arbitrary initial coherent states are likewise not covered by the diagonal Gibbs-segment certificate.

## 7. What has and has not advanced

| Question | Result in this family |
|---|---|
| Nonzero source susceptibility? | Yes for both tested M, with explicit covariance criterion |
| Observable closure retained? | Yes, exactly, for all initial states |
| B_J approximately affine in K? | Stronger: exactly affine for every J |
| Inherited M has weak-source state reduction? | No at the illustrative 1% tolerance; limiting ratio ≈48.778 |
| A responsive, state-controlled many-state regime exists? | Yes, under the aligned one-sided weak-source and initial-state assumptions |
| Universal entropy contraction or arbitrary-source state reduction? | Not established and not implied |
| Physical matter coupling or microscopic bath law derived? | No |
| Effective action or gravity derived? | No; outside T3's scope |

Failure of one coupling/rate prescription is not a no-go theorem for a broad class of information-to-physics constructions. Success here establishes a conditional expectation-level response benchmark. It does not demonstrate a noise-free single-run field, a physical source-selection mechanism or a generally covariant gravity theory.

The new physical question is sharper: **what selects the source operator and bath law, and why should their response lie sufficiently close to the chosen modular-energy direction?** Choosing M = H supplies that alignment as an assumption, not a derivation.

## 8. Reproducibility

The verifier passes **30 named symbolic/synthetic checks**, including full quantum GKSL identities, instantaneous detailed balance, source susceptibility, entropy projection, source-angle classification, driven trajectory agreement and the declared certificate's numerical illustrations. Exact algebra and the convex-mixture proof support the claims; sampled successes alone are not advertised as universal certificates.

```bash
python3 co-scientist-outputs/source-dependent-gksl-t3-v1/verify_source_dependent.py
```

The specification records every fixture, source profile and tolerance. Results contain package versions, individual errors, hashes and the outside-domain scalar-zero example. Earlier files are preserved. No observational gravity data or reserved pulsar measurement bodies were accessed.
