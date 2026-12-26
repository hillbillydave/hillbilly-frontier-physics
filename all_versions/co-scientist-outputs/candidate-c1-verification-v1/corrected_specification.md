# Candidate C-1: corrected benchmark specification

**Author and Framework Developer:** David E. Blackwell  
**Based on:** Unified Theorem Program monograph v4.8.1  
**Computational inputs fixed:** **20 November 2026, 05:00:34 UTC**  
**Input SHA-256:** `c63ba2f049b69406214d11edfeea24bb8ed758ead0c8abf9502eb58a38b2c4ca`  
**Status:** Corrected proposed scientific specification; author adoption is pending. Deterministic computational inputs were fixed before their first evaluation. This is not a public preregistration, eligibility declaration, external timestamp certification or physical-source-selection theorem.

The three constructions below are distinct. The homogeneous oscillator admits an explicit conditional scalar-stress compression. The supplied three-sector matrices are a synthetic Hermitian-operator benchmark, not yet a derived two-mode field model. The overdamped equation is a separately supplied dynamical comparison, not a consequence of either static channel construction.

## 1. Common geometry and numerical rules

Use the real symmetrized covariance

$$
X_c=X-\operatorname{Tr}(\sigma X)I,\qquad
\operatorname{Cov}_\sigma(X,Y)=\frac12\operatorname{Tr}\bigl[\sigma(X_cY_c+Y_cX_c)\bigr].
$$

The reference is full rank. The projection is covariance-orthogonal onto the fixed real space

$$
\mathcal V_K=\operatorname{span}_{\mathbb R}\{K_c,(K^2)_c\}.
$$

For three distinct eigenvalues of K this is the entire centered diagonal Hermitian space in the K eigenbasis and has dimension two. It is fixed before scoring, not selected by maximizing alignment. Form its covariance Gram matrix G and its spectral pseudoinverse, retaining eigenvalues larger than $10^{-12}\lambda_{\max}(G)$. The rank cutoff and the $10^{-14}$ numerical zero-variance cutoff are software conventions in these model units, **not physical or empirical tolerances**.

For a source M, report its raw and projected variances, signed coefficient $a=\operatorname{Cov}_\sigma(K,M)/\operatorname{Var}_\sigma(K)$, and

$$
r_{KM}^2=\frac{\operatorname{Cov}_\sigma(K,M)^2}{\operatorname{Var}_\sigma(K)\operatorname{Var}_\sigma(M)},\qquad
f_{\rm ret}=\frac{\operatorname{Var}_\sigma(P_{\mathcal V_K}M)}{\operatorname{Var}_\sigma(M)}.
$$

When $a\ne0$ and the relevant variances are positive, use

$$
M_\perp=M_c-aK_c,\qquad
\eta_{\rm geom}=\frac{\operatorname{Var}_\sigma(M_\perp)}{a^2\operatorname{Var}_\sigma(K)}
=\frac{1-r_{KM}^2}{r_{KM}^2}.
$$

Since $K_c\in\mathcal V_K$, the exact projection identity is

$$
r_{KM,\rm raw}^2=f_{\rm ret}\,r_{KM,\rm projected}^2
$$

where both normalized scores are defined. Report undefined values explicitly: a zero-variance source has no raw normalized score or retention fraction; a nonzero transverse source with zero projected variance has raw score zero, retention zero and an **undefined projected score**. Do not replace undefined values with zero or one. Raw machine-readable outputs retain floating-point residuals rather than clipping them silently.

The physical retention threshold $\tau_{\rm ret}$ and smearing tolerance $\epsilon_w$ remain **REQUIRED — UNSET**. Reporting substantial discarded variance is possible without inventing a pass/fail threshold.

## 2. FIXTURE-C1-3L: homogeneous scalar oscillator

### Assumptions and exact compression

Take the supplied canonical scalar model on a flat four-dimensional background with signature $(-,+,+,+)$, in units $\hbar=c=k_B=1$. Retain one homogeneous mode, volume one, frequency one. For this homogeneous massive free mode set **$m_{\rm field}=1$**, as required by $\omega^2=k^2+m_{\rm field}^2$ with k=0. Retain the zero-point energy; no normal-ordering subtraction is applied. Omitted spatial modes and continuum convergence are not certified.

With oscillator annihilation operator b, define

$$
q=\frac{b+b^\dagger}{\sqrt2},\qquad
p=\frac{b-b^\dagger}{i\sqrt2},\qquad
H=\frac12(p^2+q^2),\qquad
P=\frac12(p^2-q^2).
$$

Compress the already formed quadratic operators to number states $|0\rangle,|1\rangle,|2\rangle$. Do not square compressed q or p. The verification forms quadratic products in auxiliary number spaces of dimensions 6 and 9 and checks that their three-state compressions agree exactly to the declared numerical tolerance. These auxiliary dimensions are implementation checks, not a continuum/truncation convergence theorem.

The scalar stress conventions are

$$
T_{00}=\frac12\dot\psi_m^2+\frac12|\nabla\psi_m|^2+\frac12m_{\rm field}^2\psi_m^2,
\qquad
T=\dot\psi_m^2-|\nabla\psi_m|^2-2m_{\rm field}^2\psi_m^2.
$$

Uniform unit-volume smearing reduces the retained homogeneous contribution to

$$
M_E=H=\operatorname{diag}(1/2,3/2,5/2),\qquad
M_S=P=-\frac12 A,\qquad
M_T=-H+3P,
$$

$$
A=\begin{pmatrix}0&0&\sqrt2\\0&0&0\\\sqrt2&0&0\end{pmatrix}.
$$

Here S names **isotropic pressure**, not an independent anisotropic shear. The three centered channels have Gram rank two because $M_T=-M_E+3M_S$.

### Reference rule and gauge

Use the normalization and mean-energy constraints with

$$
\mu_E=\frac{\operatorname{Tr}(He^{-H})}{\operatorname{Tr}(e^{-H})}
=0.9247896173955585,
\qquad
K=H,\qquad
\sigma=\frac{e^{-H}}{\operatorname{Tr}(e^{-H})}.
$$

This is a strictly feasible instance of Appendix O.1 / T4F-L1. The unique full-rank maximum-entropy reference has probabilities approximately $(0.66524096,0.24472847,0.09003057)$. The choice $K=\beta H$ with $\beta=1$ fixes the representative by the specified Hamiltonian. It is not simultaneously the traceless gauge or the canonical $K_{\rm can}=-\log\sigma$ gauge. Those representatives require their corresponding identity shift, and leave centered geometry unchanged.

Within this fixture, H is the chosen oscillator Hamiltonian. The physical justification for using this informational representation/reference outside the fixture remains H-K/HA3 and HA4, not a derived law.

### Coefficients fixed before evaluation

For

$$
M_D=c_EM_E+c_TM_T+c_SM_S
=(c_E-c_T)H+(3c_T+c_S)P,
$$

use these controls:

| Case | $(c_E,c_T,c_S)$ | Raw $r^2$ | Projected $r^2$ | $f_{\rm ret}$ |
|---|---|---:|---:|---:|
| Energy baseline | (1,0,0) | 1 | 1 | 1 |
| Trace | (0,1,0) | 0.111009812 | 1 | 0.111009812 |
| Mixed primary | (1,1/4,1/2) | 0.288045761 | 1 | 0.288045761 |
| **Corrected exact cancellation** | **(1,1,−3)** | Undefined | Undefined | Undefined |
| Transverse control | (1,1,0) | 0 | Undefined | 0 |
| Original positive-three row, retained as a negative control | (1,1,3) | 0 | Undefined | 0 |

The last three sources are respectively 0, 3P and 6P. The draft’s positive-three cancellation row is therefore incorrect, while its later parenthetical negative-three correction is correct. For the trace and mixed cases, $\eta_{\rm geom}$ is approximately 8.008212737 and 2.471670598 respectively. Their nonzero $[K,M]$ prevents importing the commuting weak-static entropy-ratio theorem without a new dynamical argument. In particular, $r^2$ discards the sign: trace has a=−1 whereas energy has a=1.

## 3. Supplied three-sector synthetic extension

### What is specified, and what is not

Retain the supplied **three-dimensional** matrices unchanged for numerical evaluation. Call this **FIXTURE-C1-2M-SYN** (a provisional label preserving the draft’s 2M identifier), not a verified two-mode scalar-field compression. State labels are abstract sector labels until a field embedding is supplied.

Choose $H_{\rm info}=K=\operatorname{diag}(1,2,3)$, inverse temperature one, and the normalization/mean-energy constraint with

$$
\mu_E=1.4247896173955585.
$$

The same reference probabilities follow. This is another conditional T4F-L1 construction, not an independently selected physical reference.

For the supplied amplitude vector $s=(s_0,s_1,s_2)$, use

$$
M_E(s)=\begin{pmatrix}
0.5s_0&0.1s_1&0\\
0.1s_1&1.5s_1&0.15s_2\\
0&0.15s_2&2.5s_2
\end{pmatrix},
$$

$$
M_T(s)=\begin{pmatrix}
-0.5s_0&0&0.8s_2\\
0&-1.5s_1&-0.2s_1\\
0.8s_2&-0.2s_1&-2.5s_2
\end{pmatrix},
$$

$$
M_S(s)=\begin{pmatrix}
0.2s_0&0&-0.3s_1\\
0&-0.6s_2&0.7s_2\\
-0.3s_1&0.7s_2&0.4s_0
\end{pmatrix}.
$$

“Energy,” “trace” and “shear” are channel names in this synthetic extension; these matrices have **not** been derived by compressing the canonical field stress operators. Full centered channel Gram rank three confirms independence of these matrices only. It does not establish their physical identities or produce a third independent direction in the rank-two projected algebra.

### Profile normalization and finite class

Fix the amplitude profiles

$$
s^{(0)}=(1,1,1),\qquad s^{(1)}=(0.6,1.6,0.8),\qquad s^{(2)}=(0.7,0.7,1.6).
$$

All have sum three. They are **not probability vectors summing to one**. Their normalized cell probabilities are $\alpha_j=s_j/3$. The reported matrices and Gram numbers use the supplied s, unchanged. Applying the same homogeneous matrix formulas directly to $\alpha$ instead divides every channel by three: alignment/retention scores remain unchanged, Gram eigenvalues divide by nine and its determinant divides by $9^3$.

An optional explicit *synthetic* spatial realization uses three equal cells of $[0,2\pi)$, density $w_s(x)=s_j/(2\pi)$ on cell j, and fixed operator-valued kernels $F_X(x)=3B_{X,j}$ there, with $M_X(s)=\sum_js_jB_{X,j}$. Then $\int w_s dx=1$ and $\int w_sF_Xdx=M_X(s)$. This realizes a piecewise-constant smearing of **prescribed matrices**, not a scalar-field stress construction. It does not justify replacing the kernels with $T_{00}$, T or a shear tensor. No Gaussian/localization continuum class is certified by these three profiles.

Freeze coefficient cases (1,0,0), (0,1,0), (0,0,1) and (1,1/4,1/2), and report raw/projected scores, retention, signed a and geometric contamination. The supplied static table and uniform Gram spectrum reproduce at their quoted precision. The actual computed raw/projected ranges over this **finite three-profile class** are

| Channel case | $R_w^{\rm raw}$ | $R_w^{\rm projected}$ |
|---|---:|---:|
| Energy | 0.226696592 | 0.241288222 |
| Trace | 0.161454138 | 0.241288222 |
| Synthetic shear | 0.032026062 | 0.055004537 |
| Mixed primary | 0.323667426 | 0.299857366 |

These are finite-set maxima-minus-minima, not upper bounds over an unspecified continuum of profiles. A threshold remains unset. A large projected score with low retention is not evidence of source selection.

### Requirements for a genuine two-mode replacement

Choose one Hilbert space and actual field expansion before attaching a two-mode physical interpretation. Two independently truncated two-level oscillators give $\mathbb C^2\otimes\mathbb C^2\cong\mathbb C^4$. The direct sum $\mathbb C^2\oplus\mathbb C^2$ also has dimension four but is not the same tensor-product system. The vacuum-plus-one-excitation truncation has dimension three; the strictly one-excitation sector has dimension two. None is interchangeable without a declared compression and induced operators.

Specify whether the inhomogeneous spatial sector is one real standing wave or includes independent cosine and sine modes. If the model retains a four-dimensional spacetime trace while depending only on x, state the transverse/background convention explicitly. In an x-only field, $\partial_x\psi\,\partial_y\psi$ is zero; $T_{11}-T_{22}$ can instead be nonzero in a properly declared 3+1-dimensional embedding. Derive all quadratic operators before compression, with mode frequencies, normalization and embedding fixed. Until then, no physical full-rank-two-mode stress construction is claimed.

## 4. Separate T5-OD comparison: corrected norms and results

Avoid symbol collisions: $\psi_m$ denotes the matter scalar, u the first-order comparison trajectory, $\delta v$ the velocity mismatch, and $B_2$ the acceleration supremum. The trace matrix $M_T$ is not the ODE error constant.

Supply, rather than derive from static scores,

$$
\tau\ddot\phi+\dot\phi+a\phi=b(t),\qquad
\dot u+au=b(t),\qquad
\phi(0)=u(0)=0,\qquad
\delta v=\dot\phi(0)-\dot u(0).
$$

Here $m_{\rm eff}=0.05$, $\gamma=1$, $k=0.5$, $\tau=m_{\rm eff}/\gamma=0.05$, $a=k/\gamma=0.5$, $b(t)=0.2\sin(0.7t)$ and $t\in[0,10]$. The effective ODE mass is not the scalar-field mass. Take $\delta v=0$ and 0.5. Let $d=\sqrt{1-4a\tau}=\sqrt{0.9}$.

**The required constant is**

$$
B_2=\sup_{[0,10]}|\ddot u|=0.14,
$$

not $\sup|\dot u|\approx0.1678746884$. The manuscript’s §14.3 already uses the correct second derivative; the pasted specification lost that distinction.

The theorem gives

$$
\|\phi-u\|_{\infty,[0,10]}
\le\tau\left(\frac{|\delta v|}{d}+\frac{B_2}{a}\right),
$$

$$
|\dot\phi(t)-\dot u(t)|
\le\frac{|\delta v|}{d}e^{-t/(2\tau)}
+\frac{2\tau}{d}(a|\delta v|+B_2).
$$

| Regime | Position bound | Computed maximum position error | Derivative bound at t=0 | Nondecaying bound term | Computed maximum derivative error |
|---|---:|---:|---:|---:|---:|
| A: $\delta v=0$ | 0.014000000 | 0.006873845 | 0.014757296 | 0.014757296 | 0.006074185 |
| B: $\delta v=0.5$ | 0.040352314 | 0.022384529 | 0.568155886 | 0.041109610 | 0.500000000 |

For B, the maximum derivative mismatch occurs at **t=0 exactly**. The draft’s 0.475793 cannot be the supremum over an interval containing t=0. The nondecaying term is a **bound**, not a measured long-time floor or an assertion that the trajectory converges to it.

### Analytic acceleration bound and numerical verification

For $B=0.2$, $\Omega=0.7$ and $D=a^2+\Omega^2=0.74$,

$$
u(t)=\frac B D\left[a\sin(\Omega t)-\Omega\cos(\Omega t)+\Omega e^{-at}\right],
$$

$$
\ddot u(t)=\frac{B\Omega}{D}
\left[\Omega^2\cos(\Omega t)-a\Omega\sin(\Omega t)+a^2e^{-at}\right].
$$

Let $t_c=a^{-1}\log(1+\Omega/\sqrt D)=1.1907748243$, which is below $\pi/(2\Omega)$. On $[0,t_c]$ the bracket decreases from D and is bounded below by $-a\Omega>-D$. For $t\ge t_c$, its absolute value is at most $\Omega\sqrt D+a^2e^{-at}\le D$. Thus $|\ddot u|\le B\Omega=0.14$, attained at t=0: this supplies the exact bound constant without estimating a supremum from sampled values.

The second-order solution is the sinusoidal particular solution plus its two real exponential transients. Numerical extrema are found by bracketing stationary points and checked under bracket-grid refinement; those extrema are numerical results, not interval-arithmetic certificates. Independent DOP853 integration agrees with the analytic trajectories, and their differential-equation residuals are checked. The all-time inequalities come from §14.3 and the analytic acceleration bound, not from a sampled grid alone.

## 5. Scope and open obligations

- These are synthetic/model calculations, not pulsar predictions, held-out results or empirical registration.
- No physical source law, bath law, GKSL generator or microscopic informational trajectory is selected by a static covariance score. T3 closure and quantum-state reconstruction require their own dynamical hypotheses.
- Noncommuting sources do not inherit the commuting weak-static entropy-ratio formula merely because their geometric $\eta$ is computable.
- T4F-L4 is the local sensitivity bound in **§12.15**. No admissible K neighborhood, its diameter or numerical derivative bound was supplied here; physical reference robustness has not been tested by fixing one K.
- HA1/HA2, H-K/HA3, HA4 and smearing/continuum obligations remain tracked as appropriate. Construction of one compressed model is not control of omitted modes or a continuum limit.
- T5 action/memory/noise emergence, T6 joint coupling, T7 gravity and T8 empirical gates remain open. Small error in a supplied ODE is not their completion.
- Unresolved `[cite: n]` markers are not usable bibliography entries. They have not been promoted into verified references; stable manuscript section identifiers are used instead.
- The monograph v4.8.1 is preserved. This corrected supplement has not been silently inserted into it or publicly deposited.
