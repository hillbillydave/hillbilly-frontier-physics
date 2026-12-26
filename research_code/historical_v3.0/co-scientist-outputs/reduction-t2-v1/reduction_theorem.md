# Unified Frontier framework: controlled reduction T2

**18 November 2026 · v1 · Conditional theorem, benchmark specialization and T3 limits**

## Checkpoint conclusion

The proposed reduction program can be made precise, but transverse decay, a scalar invariant manifold, relative entropy dominance and a local scalar action are distinct claims.

We establish a conditional **T2a transverse error bound** and an exact **T2b invariant-submanifold criterion**. The official two-level benchmark satisfies the latter under its declared D1 dynamics. Its reduced entropy is the exact population function D_diag(φ), not just φ²/2.

A new counterexample within D1 is important: without sufficiently strong dephasing, coherence can decay more slowly than the population departure. Both vanish absolutely, yet the neglected entropy eventually dominates the scalar-only quadratic estimate. Therefore the benchmark does not justify unconditional relative scalar dominance.

Finally, stable-mode elimination can produce memory, initial-slip terms and colored noise rather than a unique local action. T3 needs a microscopic dynamical specification and controlled matching assumptions. No curvature coupling or gravity action is derived in this note.

## 1. Separate the requested claims

The statement “ξ = O(ε)” is a bound on a neighborhood or tube. It is not, by itself, a graph ξ = h(φ,J) invariant under the dynamics. Similarly, D − φ²/2 small in absolute units does not imply a small relative error when φ also approaches zero.

For the entropy, introduce two small quantities separately: the state amplitude a and the dimensionless transverse-coupling ratio ε/γ. Here ε and γ have rate units when φ and ξ are dimensionless. The latter ratio must be small; writing ε alone as an unspecified small number hides a timescale.

Positive information geometry supplies a norm, not a damping mechanism. Uniform dissipativity and control of the trajectory within a regular state-space chart must come from the dynamics. A fixed reference is assumed below unless otherwise stated.

## 2. T2a: a conditional transverse estimate

### Assumptions

Let φ be scalar, ξ belong to a finite-dimensional transverse space, and H be a fixed positive-definite reference Fisher matrix. Define r = ||ξ||_H. On the time interval considered, assume

$$
\dot\xi=A(s)\xi+R(\phi,\xi,J,s),
$$

$$
\frac12[HA(s)+A(s)^TH]\preceq-\gamma H,
\qquad \gamma>0,
$$

$$
\|R\|_H\le\varepsilon(|\phi|+r),\qquad 0\le\varepsilon<\gamma.
$$

The bound is uniform over the allowed source histories. The solution must remain in the chart where the assumptions hold. A long-time claim additionally requires forward confinement there; local assumptions do not guarantee it. If a bound is supplied component by component, its conversion to this norm introduces dimension/metric constants that must be included in ε.

Skew rotations are allowed in A. This matters for the qubit: its Hamiltonian rotation is not necessarily a small residual, but it contributes zero to the Fisher-norm growth. Positive damping eigenvalues alone are weaker than the displayed contractivity condition and need not give the same prefactor-one bound in an arbitrary norm.

### Statement

Set α = γ − ε > 0. Then

$$
\boxed{
 r(s)\le e^{-\alpha(s-s_i)}r(s_i)
 +\varepsilon\int_{s_i}^s e^{-\alpha(s-v)}|\phi(v)|\,dv.
}
$$

In particular, if |φ| ≤ M,

$$
r(s)\le e^{-\alpha(s-s_i)}r(s_i)
+\frac{\varepsilon M}{\alpha}[1-e^{-\alpha(s-s_i)}],
\qquad
\limsup r\le\frac{\varepsilon M}{\gamma-\varepsilon}.
$$

The limsup statement requires that all assumptions persist for all later times. An additional transverse forcing bounded by η adds η/α to the steady bound; it does not disappear merely because the homogeneous modes are stable.

### Proof

Taking the H-inner product of the transverse equation with ξ gives

$$
\frac12\frac{d}{ds}r^2
\le-\gamma r^2+r\|R\|_H
\le-(\gamma-\varepsilon)r^2+\varepsilon|\phi|r.
$$

Division for r > 0, with the upper Dini derivative at r = 0, yields D⁺r ≤ −αr + ε|φ|. The integrating-factor comparison proves the result. This is a norm estimate, not a signed component inequality.

If H moves with the reference or basis, the energy derivative also contains ξᵀḢξ. The corresponding assumption is (Ḣ + HA + AᵀH)/2 ≼ −γH. Neither a varying reference nor its connection terms can be omitted while retaining the fixed-H theorem.

## 3. T2b: when there really is an invariant scalar sector

For an exact invariant plane ξ = 0, require

$$
R(\phi,0,J,s)=0
$$

for every admissible φ and source. Under standard local uniqueness, initial ξ = 0 then remains zero, and the equation for φ on that plane is exactly its restriction at ξ = 0. If also ||R||_H ≤ Lr with L < γ, transverse deviations decay at least as exp[−(γ−L)(s−s_i)].

These are stronger conditions than T2a. If R(φ,0,J) is nonzero, the coordinate plane is not invariant. A nearby perturbed manifold may exist, but proving that requires additional regularity, a defined autonomous or augmented driven system, suitable domains and appropriate domination of tangent dynamics. No such general existence theorem is asserted here.

### Why an attracting tube is not a scalar graph

Take a constant φ = a, bounded input J(s) = sin s and

$$
\dot\xi=-\gamma\xi+\varepsilon a\sin s.
$$

This obeys T2a's residual bound. Its asymptotic solution is

$$
\xi_{\rm per}(s)=\frac{\varepsilon a}{\gamma^2+1}
(\gamma\sin s-\cos s).
$$

It stays O(εa/γ), but at source phases 0 and π the current pair (φ,J) is identical while ξ has opposite signs. There is no single-valued graph h(φ,J) for that response. A phase-augmented or history-dependent description is different from a scalar Markov closure.

### Scalar predictions require their own error estimate

Even decay of ξ need not preserve the same scalar initial data. For example, φ̇ = ξ and ξ̇ = −ξ give a permanent scalar initial slip equal to ξ(s_i), although ξ tends to zero.

More generally, if the scalar vector field is Lipschitz with constants L_φ and L_ξ, comparison with the restricted solution gives

$$
|\phi(s)-\phi_{\rm red}(s)|
\le L_\xi\int_{s_i}^s e^{L_\phi(s-v)}r(v)\,dv
$$

for equal initial scalar coordinates and the same input. Uniform long-time tracking needs additional scalar stability or a suitable matched initial condition. A transverse bound alone does not supply it.

## 4. The entropy error budget

Assume a smooth full-rank reference and normalized tangent coordinates, so

$$
D(\phi,\xi)=\frac12\phi^2+\frac12r^2+\mathcal R_3,
\qquad |\mathcal R_3|\le C(|\phi|+r)^3.
$$

If T2a gives r ≤ δ, then

$$
\boxed{\left|D-\frac12\phi^2\right|
\le\frac12\delta^2+C(|\phi|+\delta)^3.}
$$

The cubic scalar term remains even at ε = 0. It is therefore incorrect to replace this by an unconditional O(ε²) remainder. After the initial layer, with |φ| ≤ a and δ of order εa/γ, the natural absolute estimate is O[(ε/γ)²a² + a³], with constants and chart restrictions retained.

A more faithful reduced quantity is D_red(φ) = D(φ,0). Even then, a quadratic transverse error needs ∂_ξD(φ,0) = 0 along the entire retained manifold. Orthogonality of the Hessian at one point alone does not ensure that condition: cubic terms such as φ²ξ are permitted by the entropy expansion. Without transverse stationarity, generic errors can contain terms of order a²r as well as r².

Fisher orthonormality at a point is also not the statement that the complete metric has only O(2) coordinate corrections. In the benchmark's fixed signed modular-energy coordinate, g_φφ has a generally nonzero linear derivative at φ = 0. One can change coordinates, but must then transform the dynamics and closure consistently. T2a does not need the stronger metric-normal-coordinate assumption.

### Small state amplitude is not enough for gravity

A field ξ_ε(x) = ε sin(x/ε) has uniformly small amplitude but ∂_xξ_ε = cos(x/ε), which is not small. A worldline Fisher-norm bound therefore does not by itself suppress derivative stress-energy, curvature couplings or high spatial frequencies. A gravitational effective reduction additionally needs derivative/regularity and correlation control.

## 5. Exact benchmark specialization—and its limitation

Under the already declared D1 dynamics, the official thermal benchmark has

$$
\dot\phi=-\Gamma\phi+\frac{\Gamma}{s_0}(q_J-q_0),
$$

while the transverse pair rotates with E_J and contracts with rate

$$
\kappa_\perp=\Gamma/2+\gamma_d.
$$

The rotation is skew in the reference Fisher norm. The population equation is independent of coherence, the plane ξ = 0 is exactly invariant, and

$$
r^2(s)=e^{-(\Gamma+2\gamma_d)(s-s_i)}r^2(s_i).
$$

These were already analytic properties of D1, not merely numerical observations. They give an exact state-dynamics reduction on the diagonal plane without requiring a timescale approximation. They remain properties of the specified phase-covariant source/bath coupling, not all possible matter/state dynamics.

### Exact entropy reduction on the plane

Use the previously derived D_red = D_diag(φ), including its nonlinear terms. For a coherent state with population q, let R_B = √[(1−2q)² + 4|c|²]. If the trajectory stays in a compact full-rank set R_B ≤ R_* < 1, then

$$
0\le D(q,c)-D(q,0)
\le L_*|c|^2=\frac{L_*}{2\ell_0}r^2,
\qquad L_*=\frac{2\operatorname{artanh}R_*}{R_*}.
$$

To see this, differentiate the exact entropy with respect to |c|² at fixed q. The derivative is 2 artanh(R_B)/R_B, with continuous limit 2 at R_B = 0; it is positive and increasing on [0,1). Integrating between zero and the actual coherence proves the bound. Thus D1 gives exponentially decreasing **absolute error relative to the exact population entropy** within that domain.

### Counterexample to unconditional relative scalar dominance

Set the drive J = 0, keep Γ constant and take nonzero initial population and coherence departures. Then

$$
\phi(s)=\phi_i e^{-\Gamma(s-s_i)},\qquad
\frac{r^2(s)}{\phi^2(s)}
=\frac{r_i^2}{\phi_i^2}e^{(\Gamma-2\gamma_d)(s-s_i)}.
$$

Consequently:

- If γ_d < Γ/2, transverse entropy eventually dominates the scalar quadratic estimate despite its absolute decay.
- If γ_d = Γ/2, the ratio retains its initial size.
- If γ_d > Γ/2, transverse directions decay faster than the population coordinate; with nonzero φ_i they become negligible in relative leading order.
- If coherence is initially zero, the exact invariant-plane reduction holds at every time, regardless of these relative rates.

A maintained nonzero scalar response to a static drive is another situation in which decaying coherence becomes relatively negligible. No uniform relative claim is possible at arbitrary zeros of φ.

For a controlled fixture θ₀ = log 3, Γ = 1, γ_d = 0, φ_i = 0.08 and |c_i| = 0.01, all states are physical. At elapsed model time 8, direct coherent entropy is approximately **205.68 times** φ²/2, even though the absolute entropy has decreased. This is a counterexample inside the accepted D1 parameter domain, not external observational evidence.

## 6. What physical assumptions support a reduction?

For the benchmark, the relevant assumptions are a physically selected energy basis; diagonal source coupling; a bath whose dissipator preserves the diagonal plane; a uniform transverse contraction rate; and a reference protocol that remains specified. Small transverse forcing gives a bounded error floor rather than exact invariance. A moving energy basis or transverse source can repopulate coherence.

For a slow scalar description of generic initial states, one additionally needs transverse rates large compared with the scalar/input timescales, or another explicit approximation controlling the omitted memory. The benchmark does not guarantee that hierarchy: when γ_d = 0, population relaxes at Γ while coherence amplitude relaxes only at Γ/2.

These conditions must eventually be shown for the physical matter/state/bath model. Positivity of the Fisher metric and a local equilibrium expansion cannot establish them on their own.

## 7. Why T3 does not follow from T2

### 7.1. A stable-mode countermodel produces memory

Consider a separate auxiliary model, not asserted to be the qubit's derived dynamics:

$$
\dot\phi=-a\phi+b\xi+J(s),\qquad
\dot\xi=-\gamma\xi+c\phi.
$$

Take a, γ > 0 and aγ > bc with b,c positive. The full linear system is stable. Eliminating ξ exactly gives

$$
\dot\phi=-a\phi+bc\int_{s_i}^s e^{-\gamma(s-v)}\phi(v)dv
+J(s)+b e^{-\gamma(s-s_i)}\xi_i.
$$

The reduced dynamics has a memory kernel and a hidden-initial-condition term. In Fourier space the kernel is bc/(γ−iω). Stability of the omitted coordinate did not make this expression frequency independent or select a local canonical action.

For |ω|/γ ≪ 1 and after the initial layer, a derivative expansion may be controlled:

$$
\int_0^\infty e^{-\gamma u}\phi(s-u)du
=\frac\phi\gamma-\frac{\dot\phi}{\gamma^2}
+\frac{\ddot\phi}{\gamma^3}-\cdots.
$$

That is an additional low-frequency approximation with a truncation error, not a consequence of exponential stability alone. Rewriting the exact deterministic system as a second-order damped equation does not turn it into the desired conservative, generally covariant scalar theory.

### 7.2. Thermal fluctuations need not disappear with mean coherence

If the fast equation includes additive white noise of strength √(2D_b), eliminating it also yields colored noise. In the stationary limit its contribution to the scalar equation has covariance

$$
\langle\zeta(s)\zeta(s')\rangle
=\frac{b^2D_b}{\gamma}e^{-\gamma|s-s'|}.
$$

Decay of a mean state coordinate does not establish absence of fluctuation effects. A thermal two-level system still has nonzero population variance p₀q₀ at equilibrium. An action-level reduction must specify which fluctuations and environmental variables are being integrated out, not just which mean coordinates are zero.

### 7.3. The appropriate action target

With our existing (−,+,+,+) signature, a healthy conventional scalar kinetic term is

$$
-\frac12Z_{\rm eff}(\phi)g^{ab}\partial_a\phi\partial_b\phi,
$$

not the opposite sign with positive Z. The damping gap of an open system is not automatically the mass gap of a relativistic field. Producing a local action of this form requires a microscopic action or influence description, a coarse-graining prescription, control of memory/noise and derivatives, and a specified regime for the local expansion.

Even then, “unique action” is too strong without a matching convention: field redefinitions and boundary terms can give equivalent descriptions, and undetermined local terms require physical matching. An arbitrary added f(φ)R vanishes in a prescribed flat-background state calculation, so that benchmark alone cannot determine the function multiplying curvature.

The justified next target is therefore **a controlled reduced response or influence description**, followed by a test of when it admits a local scalar-action approximation. The FR coupling remains a separate matching problem.

## 8. Status and reproducibility

| Claim | Status here |
|---|---|
| T2a norm/error bound | Proven under explicit dissipativity, residual and confinement assumptions |
| T2b exact invariant plane | Proven with the additional zero-transverse-forcing condition |
| Nearby invariant manifold under arbitrary weak forcing | Not proved; tube bound alone is insufficient |
| D1 exact diagonal-plane dynamics | Verified specialization of the declared benchmark model |
| D1 unconditional relative scalar entropy dominance | False; explicit allowed counterexample supplied |
| Absolute entropy reduction to exact D_diag | Controlled on a compact full-rank domain |
| Full matter/state/bath derivation of the reduction assumptions | Open |
| T3 unique local scalar action | Not established; memory/noise countermodels show missing hypotheses |
| Emergent curvature coupling or gravity prediction | Not derived |

The verifier passes **28 named symbolic/synthetic checks**. These include counterexamples: a passing counterexample check does not validate the rejected assertion. Numerical tests supplement the written proofs; they do not certify physical assumptions or constitute a general invariant-manifold proof.

From the workspace root:

```bash
python3 co-scientist-outputs/reduction-t2-v1/verify_reduction.py
```

The output records individual checks, source/note/script hashes, synthetic counterexample values and numerical errors. Earlier benchmark and gravity artifacts are preserved. No observational measurements or reserved cohort input bodies were accessed.
