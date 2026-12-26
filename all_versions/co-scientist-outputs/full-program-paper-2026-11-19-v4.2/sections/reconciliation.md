## Appendix M. Scoped T4 diagnostic and T5–T7 reconciliation

[[CONTRACT_M]]

This appendix incorporates the post-v4.1 algebraic reconciliation into the manuscript. It records two supplied finite-matrix candidates and exact component calculations, not a microscopic source-selection theorem, an informational origin of gravity, or an observational confirmation. All twelve supplied numerical rows are independently reproduced. The numerical agreement establishes reproducibility of these particular matrices, not historical pre-commitment, physical uniqueness, or uniform robustness. The scope contracts below distinguish proved component identities from the still-open parent programs. The existing source-specific credits and computational/editorial disclosure apply.

### M.1. Assumptions, definitions and evidentiary ledger

[[CONTRACT_M1]]

The T4 calculation uses dimensionless natural units with $\hbar=1$ and the tensor order matter then probe. Define $Z_m=Z\otimes I$, $Z_p=I\otimes Z$, and

$$
H=H_m+H_p+gZ_mZ_p,\qquad H_m=Z_m,\quad H_p=0.6Z_p,\quad g=0.25.
$$

These are two supplied qubits, not a controlled truncation of a specified continuum matter/probe theory. No error estimate justifies a larger physical Hilbert-space approximation. The fixed reference protocol is

$$
\sigma_{\mathrm{ref}}(\beta_{\mathrm{ref}})
=\frac{e^{-\beta_{\mathrm{ref}}(Z_m+0.6Z_p)}}{\operatorname{Tr}e^{-\beta_{\mathrm{ref}}(Z_m+0.6Z_p)}},
\qquad K_{\mathrm{ref}}=-\ln\sigma_{\mathrm{ref}}.
$$

Thus $K_{\mathrm{ref}}=\beta_{\mathrm{ref}}(Z_m+0.6Z_p)+cI$ with the normalization constant fixed by the reference. The reference is the product Gibbs state of the bare Hamiltonians, not the interacting Gibbs state of $H$ at nonzero $g$. The baseline uses $\beta_{\mathrm{ref}}=0.9$. The sampled reference changes recompute both $\sigma_{\mathrm{ref}}$ and $K_{\mathrm{ref}}$; they do not vary the two independently. These definitions were supplied for the audit; numerical reproduction cannot certify that their original selection preceded inspection of alignment.

For a mode of frequency $\omega_j$, the chosen local thermal jump pair is

$$
L_{j,\downarrow}=\sqrt{\gamma_j(1+n_j)}\,\sigma_-^{(j)},\qquad
L_{j,\uparrow}=\sqrt{\gamma_jn_j}\,\sigma_+^{(j)},\qquad
n_j=(e^{\beta_B\omega_j}-1)^{-1}.
$$

Here $\sigma_- = \begin{pmatrix}0&0\\1&0\end{pmatrix}$ lowers energy for the convention $H_j=+\omega_jZ/2$. The adjoint convention is

$$
\mathcal L^\dagger(A)=i[H,A]
+\sum_\ell\left(L_\ell^\dagger A L_\ell
-\frac12\{L_\ell^\dagger L_\ell,A\}\right).
$$

The Schrödinger Hamiltonian part has the opposite sign. Both vanish on this diagonal subalgebra. The probe-only candidate uses $\beta_B=1.1$, $\gamma_m=0$, $\gamma_p=0.30$ and

$$
M_1=0.6Z_p+0.4Z_mZ_p.
$$

The two-bath candidate uses $\beta_B=0.9$, $\gamma_m=0.20$, $\gamma_p=0.30$ and

$$
M_2=0.7Z_m+0.3Z_mZ_p.
$$

The transition frequencies are $\omega_m=2.0$ and $\omega_p=1.2$. The local Markovian jumps, bath parameters and readout coefficients are supplied. Their microscopic derivation and applicability at finite interaction are not established. In particular, a joint $Z_mZ_p$ observable is not automatically a probe-only measurement: a measurement instrument or readout protocol must derive its operational realization.

The separate T5 calculation supplies a finite harmonic bath, linear position coupling, a factorized initial thermal bath, and a finite history interval. It restores $\hbar$ explicitly. The Drude convolution and stable first-order response are additional mathematical test models; they are not derived from the two-qubit generator. The T6 calculation supplies a finite-dimensional full-rank state bundle, a candidate relative-entropy density and an Einstein–Hilbert term. None is an emergence theorem. There are no observational inputs in these checks.

**Assumption/failure mapping.** HA1 has no physical truncation certificate; HA2 has no derived measurement embedding; HA3/H-K has no independent microscopic informational/physical identification; HA4 supplies the reference; HA6 supplies the local generator; HA7 has only sampled temporal/reference diagnostics. F2/F9, F3/F11, F7 and F10 remain relevant limits or risks, not all demonstrated failures. F4 cannot be elevated to a universal no-go from two candidates. No state-reconstruction certificate is inferred from observable geometry (F5). HA5/F12 and the empirical failure gate F6 remain untested. Coarse-graining ambiguity F1 and projection/truncation failure F8 remain governed by Chapter 12.

### M.2. Reproduced T4 metrics and the actual closure condition

[[CONTRACT_M2]]

Let $\Delta A=A-\operatorname{Tr}(\sigma A)I$. All metrics use the reference in M.1 and the real symmetric covariance of Chapter 10. For nonzero variances and covariance, define

$$
r_{KM}^2=\frac{\operatorname{Cov}_\sigma(K,M)^2}
{\operatorname{Var}_\sigma(K)\operatorname{Var}_\sigma(M)},\qquad
\eta=\frac{1-r_{KM}^2}{r_{KM}^2}.
$$

The centered projection is $X=\operatorname{Cov}_\sigma(K,M)\Delta K/\operatorname{Var}_\sigma(K)$, so

$$
V_{\parallel}=\frac{\operatorname{Cov}_\sigma(K,M)^2}{\operatorname{Var}_\sigma(K)},\qquad
V_\perp=\operatorname{Var}_\sigma(M)-V_{\parallel},\qquad
\frac{V_\perp}{\operatorname{Var}_\sigma(M)}=1-r_{KM}^2.
$$

For a nondegenerate projected component $r_{KX}^2=1$ by construction. This is not raw physical alignment. Here $\eta=V_\perp/V_{\parallel}$ is geometric; it is not an observational noise variance or a proved stationary entropy ratio for these local amplitude-damping generators. Commutativity alone does not supply the thermal-reset/source-response hypotheses of T4D.

For $\tau_s>0$, temporal smearing is evaluated before the covariance diagnostic:

$$
\overline M(\tau_s)=\frac1{\tau_s}\int_0^\infty e^{-t/\tau_s}e^{t\mathcal L^\dagger}(M)\,dt
=(\mathcal I-\tau_s\mathcal L^\dagger)^{-1}(M).
$$

The identity $\mathcal I$ is a superoperator. Finite-dimensional GKSL evolution supplies the convergent resolvent here. The table's $\tau_s=0$ denotes the unsmeared limit, not substitution into the singular prefactor form. For every listed row the one-dimensional projected score is 1; only the raw score is tabulated. The closure diagnostic is

$$
\varepsilon_{\mathrm{cl}}=
\frac{\|\mathcal L^\dagger K_{\mathrm{ref}}-
\Pi^{F}_{\operatorname{span}_{\mathbb R}\{I,K_{\mathrm{ref}}\}}
\mathcal L^\dagger K_{\mathrm{ref}}\|_F}
{\|\mathcal L^\dagger K_{\mathrm{ref}}\|_F}.
$$

This Frobenius fit is distinct from the covariance source projection. A zero denominator would require separate reporting; it does not occur in the twelve rows. The diagnostic alone is not a state or trajectory error certificate.

**Candidate 1.** The relative closure residual is $0.742284800$ throughout its listed sweep.

[[_TABLE_1_]]

**Candidate 2.** The relative closure residual is $0.284102642$ throughout its listed sweep.

[[_TABLE_2_]]

All quantities in these tables are supplied-model diagnostics. The baseline discarded fractions are about 98.14% and 82.17%. Smearing does not turn a projected score into a raw score. The displayed reference and smearing grids are samples, not suprema over a physically justified admissible class. Reference perturbation changes the reference protocol; it is not outcome-driven refitting in this reproduced calculation.

**Exact closure criterion.** Define the actual energy-relaxation rates

$$
\lambda_j=\gamma_j(1+2n_j)=\gamma_j\coth(\beta_B\omega_j/2).
$$

Direct jump-operator multiplication gives

$$
\mathcal L^\dagger K_{\mathrm{ref}}
=-\beta_{\mathrm{ref}}\left[a\lambda_mZ_m+b\lambda_pZ_p
+(a\gamma_m+b\gamma_p)I\right],\qquad a=1,\ b=0.6.
$$

For $\beta_{\mathrm{ref}}>0$ and $a,b\ne0$, independence of $I,Z_m,Z_p$ proves

$$
\mathcal L^\dagger K_{\mathrm{ref}}\in\operatorname{span}_{\mathbb R}\{I,K_{\mathrm{ref}}\}
\quad\Longleftrightarrow\quad \lambda_m=\lambda_p.
$$

Indeed, the two nonconstant coefficients must be proportional to $(a,b)$; their nonzero weights cancel. The identity coefficient is unrestricted because the span contains $I$. Unequal $\gamma_j$ alone neither proves nor disproves closure; equal $\gamma_j$ does not guarantee equal $\lambda_j$ at different frequencies. Unequal nonzero $a,b$ are not an independent obstruction. A vanishing weight or degenerate modular variance is a different domain and must not be covered by this equivalence without reanalysis.

**Correct causal interpretation.** Every Hamiltonian term and both readouts are diagonal. Consequently $[H,K_{\mathrm{ref}}]=0$, and the entire diagonal observable evolution is independent of $g$. The coupling does not mix these eigenbases or cause the reported closure defect. The common $\beta_{\mathrm{ref}}$ factor cancels from the relative Frobenius residual. Candidate 2's product reference is stationary under its supplied generator, yet $K_{\mathrm{ref}}$ is not adjoint-span closed. This does not establish interacting Gibbs equilibrium.

Both unsmeared baselines use the same reference. Since their alignment formula has no generator argument, its increase from $0.018581808$ to $0.178289430$ is due to changing the readout, not bath matching. Changing readout and bath together cannot identify a bath-induced improvement in raw geometry. Neither construction derives a modular source or proves strong alignment.

### M.3. T5A: influence action, susceptibility and confinement

[[CONTRACT_M3]]

Consider the supplied finite-bath Hamiltonian

$$
H_{\mathrm{tot}}=\frac{p^2}{2m}+V_S(q)
+\sum_k\left(\frac{p_k^2}{2m_k}+\frac12m_k\omega_k^2x_k^2\right)-qB,
\qquad B=\sum_kc_kx_k,
$$

with $m,m_k,\omega_k,\beta>0$, real $c_k$, and initial state $\rho_S(0)\otimes e^{-\beta H_B}/Z_B$. Real histories lie on a finite interval $[0,T]$ with the regularity needed by the displayed integrals. Define $q_c=(q^++q^-)/2$ and $q_q=q^+-q^-$. The exact Gaussian bath trace has

$$
\mathcal F[q^+,q^-]=\exp\!\left(\frac{i}{\hbar}S_{\mathrm{IF}}[q_c,q_q]\right),
$$

$$
S_{\mathrm{IF}}=
\int_0^Tdt\int_0^t ds\,q_q(t)\mu_{\mathrm{ret}}(t-s)q_c(s)
+\frac{i}{2\hbar}\int_0^Tdt\int_0^Tds\,q_q(t)\nu(t-s)q_q(s),
$$

where

$$
\mu_{\mathrm{ret}}(\tau)=\Theta(\tau)\sum_k\frac{c_k^2}{m_k\omega_k}\sin(\omega_k\tau),\qquad
\nu(\tau)=\frac12\langle\{B_{\mathrm{free}}(\tau),B_{\mathrm{free}}(0)\}\rangle_B
=\sum_k\frac{\hbar c_k^2}{2m_k\omega_k}\coth(\beta\hbar\omega_k/2)\cos(\omega_k\tau).
$$

The force mean is zero. The result follows by evaluating the bath's Gaussian generating functional: the second connected moment is the last nonzero cumulant; its commutator part gives the retarded term and its symmetric part gives the noise term. Equivalently, solve each driven oscillator and use its thermal second moments. There is no small-$c_k$ expansion in this finite Gaussian elimination. The imaginary action gives the real damping factor $\exp[-\int q_q\nu q_q/(2\hbar^2)]$, consistent with the stated definition of $\nu$. A continuum limit, ultraviolet regularization and a white-noise replacement would each require additional assumptions and bounds.

The retarded sign can be checked independently from the driven bath equation:

$$
B(t)=B_{\mathrm{free}}(t)+\int_0^t\mu_{\mathrm{ret}}(t-s)q(s)\,ds,
\qquad
m\ddot q+V_S'(q)-\mu_{\mathrm{ret}}*q=B_{\mathrm{free}}.
$$

Thus the positive sign in $S_{\mathrm{IF}}^{\mathrm{ret}}$ follows from $H_{\mathrm{int}}=-qB$ and these kernel definitions, not from positivity of the kernel. The susceptibility need not be pointwise nonnegative: a single oscillator at $\tau=3\pi/(2\omega_k)$ gives $-c_k^2/(m_k\omega_k)<0$ when $c_k\ne0$.

To expose the friction/boundary distinction, set

$$
\kappa_B(\tau)=\sum_k\frac{c_k^2}{m_k\omega_k^2}\cos(\omega_k\tau),\qquad
\mu_{\mathrm{ret}}(\tau)=-\kappa_B'(\tau)\quad(\tau>0).
$$

Integration by parts gives

$$
\mu_{\mathrm{ret}}*q
=\kappa_B(0)q(t)-\kappa_B(t)q(0)
-\int_0^t\kappa_B(t-s)\dot q(s)\,ds.
$$

This explicitly produces the potential shift and initial-slip term when rewriting position response as friction. No freely adjustable boundary term is added to repair a bulk-sign choice. Other boundary preparations or a counterterm define corresponding changes that must be stated. The nonnegative Drude exponential used in M.4 is a friction/convolution test kernel; it must not be identified with the finite-bath oscillatory susceptibility by notation alone.

For the bare harmonic potential $V_S=m\omega_0^2q^2/2$ and no counterterm, completing the square yields

$$
V_{\mathrm{tot}}=
\frac12\sum_km_k\omega_k^2\left(x_k-\frac{c_kq}{m_k\omega_k^2}\right)^2
+\frac12\left(m\omega_0^2-\sum_k\frac{c_k^2}{m_k\omega_k^2}\right)q^2.
$$

Strict confinement therefore requires $m\omega_0^2>\sum_k c_k^2/(m_k\omega_k^2)$. Equality leaves a flat direction, while a negative remaining coefficient gives an unbounded quadratic potential. Exact bath integration does not certify confinement. A compensating counterterm must be declared as part of a different supplied Hamiltonian. This component derivation does not identify $q$ with the T3 informational coordinate or derive the T4 source/readout.

### M.4. T5B: separate kernel and trajectory estimates

[[CONTRACT_M4]]

For $\gamma\ge0$, $\omega_c>0$, $t\ge0$ and $f\in C^1([0,t])$, let $K_D(u)=2\gamma\omega_c e^{-\omega_c u}$ for $u\ge0$. Direct integration gives

$$
\int_0^tK_D(u)\,du=2\gamma(1-e^{-\omega_ct}),\qquad
\int_0^\infty u\omega_ce^{-\omega_cu}\,du=\omega_c^{-1}.
$$

Subtracting the local value inside the convolution and retaining the missing tail gives

$$
\int_0^tK_D(u)f(t-u)\,du-2\gamma f(t)
=\int_0^tK_D(u)[f(t-u)-f(t)]\,du-2\gamma e^{-\omega_ct}f(t).
$$

The mean-value estimate $|f(t-u)-f(t)|\le u\|f'\|_{\infty,[0,t]}$ and the triangle inequality prove

$$
\left|\int_0^tK_D(u)f(t-u)\,du-2\gamma f(t)\right|
\le\frac{2\gamma}{\omega_c}\|f'\|_{\infty,[0,t]}
+2\gamma e^{-\omega_ct}|f(t)|.
$$

No weak-coupling hypothesis is needed for this convolution inequality. A uniform convergence claim still needs a controlled history class and treatment of the initial layer; arbitrary cutoff-dependent rapid histories are not controlled merely by taking $\omega_c$ large. If $f=\dot q$, the required regularity is correspondingly on the velocity. This estimate alone does not control the noise kernel or reduced state.

Separately, for a supplied stable scalar equation $\dot y+\alpha y=s_{\mathrm{loc}}+r$, $\alpha>0$, compare $\dot{\widetilde y}+\alpha\widetilde y=s_{\mathrm{loc}}$ with the same initial data. Variation of constants proves

$$
e(t)=y(t)-\widetilde y(t)=\int_0^te^{-\alpha(t-s)}r(s)\,ds,\qquad
|e(t)|\le\frac{1-e^{-\alpha t}}{\alpha}\|r\|_{\infty,[0,t]}.
$$

Constant-sign constant forcing attains the bound. At fixed finite $t$, the coefficient tends to $t$ as $\alpha\downarrow0$; the infinite-time bound $\|r\|_\infty/\alpha$ is not uniform in that limit. An initial-layer kernel discrepancy need not have a small supremum on an interval containing zero, even when its time-integrated effect is small. Passing from the kernel estimate to a trajectory result requires deriving the actual remainder and propagator; the first-order equation here is not the derived second-order harmonic dynamics. Neither estimate is a trace-distance/Bures-distance state bound, a colored-to-white noise theorem, or a long-time microscopic Markovian-limit theorem.

### M.5. T6: constrained variation and conditional stress accounting

[[CONTRACT_M5]]

The following is a supplied candidate action, not a result of the T4/T5 calculations:

$$
\mathcal A_0=\int d^4x\sqrt{-g}\left[
\frac{R}{2\kappa}-\alpha\operatorname{Tr}\rho(\ln\rho+K)
+\mathcal L_{\mathrm{MPB}}(\rho,g)\right].
$$

The state/reference fibers are finite-dimensional; $\rho,\sigma$ lie in the full-rank domain wherever matrix logarithms are differentiated. The relative entropy is dimensionless, so $\alpha$ must have the units of the chosen Lagrangian density. The matter–probe–bath density and physical reference generator are not specified by this notation. The Einstein–Hilbert term, entropy coupling and state bundle are inputs, not derived gravitational structure.

With spacetime-volume pairings and Hermitian multipliers, impose $\operatorname{Tr}\rho=\operatorname{Tr}\sigma=1$, $K+\ln\sigma=0$ and $\partial_t\sigma-\mathcal L_{\mathrm{ref}}[g](\sigma)=0$. Multiplier variation supplies each constraint. Field variation of a fixed pairing includes both $\langle\delta\lambda,\mathcal C\rangle$ and $\langle\lambda,\delta\mathcal C\rangle$; metric variation also varies the pairing/volume and any metric-dependent transport. Constraint-volume terms may be set to zero only after imposing the constraints, not before variation.

The modular Fréchet derivative is

$$
\delta K=-D\ln(\sigma)[\delta\sigma]
=-\int_0^\infty(\sigma+sI)^{-1}\delta\sigma(\sigma+sI)^{-1}\,ds.
$$

Only commuting perturbations allow replacement by $-\sigma^{-1}\delta\sigma$. Eliminating $K$ before variation or retaining its multiplier are consistent alternatives. For the latter, $\delta K$ gives $\Lambda_{\mathrm{mod}}=\alpha\rho$ under the stated base action. At a fixed fiber, and assuming the displayed matter density depends on $\rho$ but not $\sigma$, the formal state stationarity condition is

$$
-\alpha(\ln\rho+I+K)
+\frac{\delta\mathcal L_{\mathrm{MPB}}}{\delta\rho}+\lambda_\rho I=0.
$$

A Gibbs-like rewriting requires $\alpha\ne0$ and is implicit whenever the matter derivative depends on $\rho$. It does not prove existence, uniqueness or a dynamical initial-value law for $\rho$. Algebraic normalization at stationarity is not dynamical constraint propagation.

For a linear reference generator, the reference equation includes

$$
\alpha D\ln(\sigma)[\rho]+\lambda_\sigma I
-\frac1{\sqrt{-g}}\partial_t(\sqrt{-g}\Lambda_{\mathrm{ref}})
-\mathcal L_{\mathrm{ref}}^\dagger[g](\Lambda_{\mathrm{ref}})=0,
$$

subject to the specified endpoint variations. The volume-weighted derivative follows directly by integration by parts. A physical clock/foliation and a Hilbert-space connection are needed to promote the coordinate $\partial_t$ to an appropriate covariant transport. This requirement already exists for a nontrivial finite-dimensional bundle; it is not solely an infinite-dimensional QFT issue.

A trace-preserving reference generator preserves $\operatorname{Tr}\sigma$ along its evolution. On an assumed strictly positive trajectory, defining $K=-\ln\sigma$ preserves modular consistency identically with $\dot K=-D\ln(\sigma)[\dot\sigma]$. These are component statements, not propagation of every constraint of an unspecified joint metric/state theory. Primitivity is not necessary for full-rank preservation: identity evolution preserves every full-rank initial state and is not primitive.

Use signature $(-,+,+,+)$ and

$$
T_{\mu\nu}=-\frac2{\sqrt{-g}}\frac{\delta S_{\mathrm{nongrav}}}{\delta g^{\mu\nu}}.
$$

With compactly supported metric variations or suitable boundary terms, the supplied coefficient $R/(2\kappa)$ gives $G_{\mu\nu}=\kappa T_{\mu\nu}$. For $D=\operatorname{Tr}\rho(\ln\rho-\ln\sigma)$ with no additional explicit metric dependence at fixed fiber, $\delta\sqrt{-g}=-\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}/2$ gives

$$
T_{\mu\nu}^{\mathrm{info}}=-\alpha Dg_{\mu\nu}.
$$

Any actual metric dependence of states, transport, reference generator, matter/bath sector or constraints adds its own response. The displayed contribution is not the complete stress of a closed physical model.

For an assumed diffeomorphism-invariant complete nongravitational action, use the consistent convention $\delta_\xi g^{\mu\nu}=-(\nabla^\mu\xi^\nu+\nabla^\nu\xi^\mu)$. On shell for all its dynamical fields, the field-variation terms vanish, and integration by parts of the metric variation with compactly supported $\xi$ gives $\nabla^\mu T_{\mu\nu}^{\mathrm{tot}}=0$. This is a conditional Noether accounting identity, not proof that the proposed unspecified action meets all its premises.

For a subsystem define $\nabla^\mu T_{\mu\nu}^{\mathrm{sub}}=Q_\nu$. Omission of a bath does not logically require $Q_\nu\ne0$; it must be calculated and may vanish. In a homogeneous FLRW perfect-fluid description, the lower-index convention gives

$$
\dot\rho+3H(\rho+p)=-Q_0.
$$

An alternative scalar energy-input convention may define $Q=-Q_0$, but must not silently identify the two. Total conservation requires a consistent accounting of all exchanges and stresses; a fixed reference cannot be declared variationally on shell without its field equation. No matter/bath action, covariant generator, total well-posedness proof or complete stress tensor is supplied by this audit.

### M.6. T7: what the conditional metric calculation does not derive

[[CONTRACT_M6]]

The formal equation $G_{\mu\nu}=\kappa(T_{\mu\nu}^{\mathrm{MPB}}+T_{\mu\nu}^{\mathrm{info+ref}})$ is conditional on the postulated Einstein–Hilbert action and a complete variation. Its Einstein operator is not an informational emergence result. T7A must still derive the relevant operator content, coupling coefficients and physical matter metric from the adopted microscopic/effective construction rather than insert them as targets.

Writing $g_{\mu\nu}=g_{\mu\nu}^{\mathrm{GR}}+\epsilon h_{\mu\nu}+\cdots$ is an ansatz. A T7B proof must supply the equations, existence/branch and boundary assumptions, a specified norm and regime, and control of both source and solution remainders. Small extra-source assumptions are hypotheses to derive or independently justify, not measured conclusions. A source bound alone does not automatically give a uniform potential/solution bound on arbitrary domains.

A static weak-field comparison can target $\nabla^2\Phi=4\pi G_N\rho_m+\mathcal R_{\mathrm{src}}$ only after physical metric identification and the usual source/constraint restrictions have been established. In particular, $\Phi=\Psi$ is not a freely available gauge choice in the presence of anisotropic stress. Weak informational coupling and weak gravitational field are distinct small-parameter assumptions unless a model relates them. No numerical source bound or remainder constant is invented here.

T7C determines whether departures exist; a zero departure is a valid result. Even $D=0$ at $\rho=\sigma$ does not alone prove that all reference, bath and constraint stresses vanish. A Yukawa-like potential written as a candidate form does not establish its derivation, source normalization, total Newtonian amplitude or physical applicability. Appendices C, H and K remain conditional or exploratory records, and Appendix L remains inactive protocol history. None is promoted into a T7 proof by this reconciliation.

### M.7. T8 boundary, reproduction and completion status

[[CONTRACT_M7]]

The active draft remains the future-block timing-residual variance with divisor $n$, as specified in Chapter 22. The standalone template is unchanged from v4.1. No proxy bridge, eligibility declaration, numerical decision threshold, external registration or replication result is supplied by the present appendix. No reserved measurement bodies or held-out outcomes are accessed. HA5/F12 remains open; diagnostic agreement does not pass T8A or T8B and is not a T8C result.

The edition retains three separate verifier scopes: the 32 retained theorem/kinematic/structural checks, the 24 earlier synthetic projection/source-map checks, and the additional finite-model reconciliation checks. The new script reproduces all twelve supplied rows, checks the diagonal adjoint formula and coupling independence, and tests the listed kernel, response, modular-derivative and fixed-fiber metric identities. Numerical fixtures supplement the proofs above; they are not formal proof-assistant certification or physical confirmations. The equal-rate algebra check is a mathematical witness, not a newly selected physical candidate or an alignment-tuning procedure.

Reproduction uses the edition-local scripts and JSON records. No full research/code ZIP is created. The statements established here are the supplied-model diagnostics, the conditional closure equivalence, finite Gaussian-bath component formulas and the explicitly scoped inequalities/variations. The parent physical T4 construction, general T5 elimination, coupled T6 theory, T7 matching and T8 confirmation retain their earlier open/gated statuses.
