## 12. T4E — Matter-to-Source Mapping Program

The response calculation in Chapter 7 begins with $M$ and computes $\phi$. The principal missing physical bridge is

$$
\boxed{T_{\mu\nu}\longrightarrow M\longrightarrow\phi.}
$$

The arrow is schematic: the stress tensor alone is not asserted to determine a unique internal probe operator. Matter sectors with the same stress tensor can have different microscopic interactions, response channels and reference preparations. A valid construction must identify what additional physical information makes the map meaningful, including how matter supplies the driving history $J$ and which operator it couples to.

### 12.1. T4E.1 — Projection principle: an open construction

Seek a physically justified map $M=\mathcal P(T_{\mu\nu})$, or more explicitly

$$
M=\mathcal S[\mathcal M]
=\mathcal S[T_{\mu\nu};\mathcal I,\mathcal B,\mathcal R_{\mathrm{ref}}],
$$

where $\mathcal M$ denotes the specified matter model, $\mathcal I$ the matter–probe interaction, $\mathcal B$ the bath construction and $\mathcal R_{\mathrm{ref}}$ the independent reference protocol. This notation defines a target, not an existing universal source functional.

The construction must specify the input object—microscopic stress operator, classical field or state expectation—and the output probe Hilbert space and operator. It must explain coarse-graining, source units, coupling normalization and the reduction producing $H_J=H+g_JJM$ or a justified alternative. It must not confuse a stress-derived scalar amplitude $J$ with a derivation of the operator direction $M$. The effective dissipator and its frequency/amplitude validity domain are part of the same physical problem.

**Current status: open.** Choosing a projection after looking at the desired $r_{KM}^2$ is model selection, not an independently derived matter-to-source map.

### 12.2. T4E.2 — Maximum Alignment Theorem

Fix the full-rank $\sigma$ and Hermitian $K$ with $v=\operatorname{Var}_\sigma(K)>0$. Use the real covariance form of Chapter 10. Consider all Hermitian $M$ with $\operatorname{Var}_\sigma(M)=1$.

**Theorem — signed maximum and equality class.**

$$
\operatorname{Cov}_\sigma(K,M)^2\le v\operatorname{Var}_\sigma(M)=v,
\qquad
\max_M\operatorname{Cov}_\sigma(K,M)=\sqrt v.
$$

The signed maximum is attained exactly by

$$
\boxed{M=cI+\frac{K-\mu_0I}{\sqrt v},\qquad c\in\mathbb R.}
$$

Maximizing squared covariance instead permits both signs:

$$
M=cI\mathbin{\pm}\frac{K-\mu_0I}{\sqrt v}.
$$

Equivalently, equality in squared Cauchy–Schwarz requires $M=aI+bK$ with $b\ne0$, and unit variance fixes $|b|=1/\sqrt v$.

**Proof.** Center the observables and apply Cauchy–Schwarz in the covariance inner product on observables modulo identity shifts. Its positivity and identity kernel were established in Chapter 10. Equality requires the centered operators to be proportional. Unit variance fixes the magnitude of the proportionality coefficient; its positive sign maximizes the signed covariance, while either sign maximizes its square. Full rank excludes additional null directions.

Since $K$ commutes with $\sigma$, the same result follows directly from Hilbert–Schmidt Cauchy–Schwarz applied to $(K-\mu_0I)\sigma^{1/2}$ and $(M-\langle M\rangle_\sigma I)\sigma^{1/2}$. This also connects the result to the earlier covariance-optimization benchmark.

**Uniqueness convention.** There is no unique literal operator $M\propto K$ without qualification. The signed optimizer is unique after centering and fixing the covariance norm; arbitrary identity shifts remain otherwise. Squared alignment also has a sign degeneracy. The normalized centered representative is $(K-\mu_0I)/\sqrt v$ for the signed maximum. These are exact optimization facts, not evidence that physical matter realizes the optimum.

An admissible physical source class can impose locality, symmetry, interaction or resource constraints that exclude this operator. Such restrictions must enter the optimization before its maximum is interpreted physically. Relabeling the unconstrained optimum as a principle of matter does not solve T4E.1 or T4B.

### 12.3. T4E.3 — Physical derivation criterion

A successful candidate must:

1. Specify its matter sector and the status of $T_{\mu\nu}$, including the source-preparation and measurement setting.
2. Define the map $\mathcal S$ from a stated interaction/probe/bath construction, with its coarse-graining and physical validity domain.
3. Derive $M=\mathcal S[\mathcal M]$ and the applicable response generator rather than imposing $M=H$ or $M=K$ for favorable reduction.
4. Fix the reference protocol independently and compute $r_{KM}^2$, $a$, $M_\perp$ and $\eta$ when their denominators are nonzero.
5. Determine whether useful alignment follows without post-outcome tuning, then prove the required stationary or history-domain tolerance. A high alignment score alone is not a finite-history certificate.

“Without tuning” here rules out retuning the operator/reference after examining the desired alignment. A claim of generic or universal physical emergence additionally needs a specified family, limiting parameter and meaning of genericity, as in Section 11.3. Legitimate physical parameters are not forbidden; their selection and predictive role must be declared before testing.

**Success criterion.** The source direction and effective law are predictions of the specified physical construction, and their resulting reduction quality is calculated rather than built into the definition. **Failure criterion for a claimed derivation:** the operator, reference or bath law is still chosen merely to obtain the target alignment or scalar equation. An unfavorable derived $\eta$ is a valid negative result for that candidate, not a reason to silently replace it.

**Current status: open; central physical frontier.** T4C, T4D and T4E.2 supply exact diagnostics and mathematical targets. They do not supply the microscopic matter-to-source map.
