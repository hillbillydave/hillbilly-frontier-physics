## 10. T4C — Alignment stability theorem

### 10.1. Covariance geometry and domain

Fix the finite-dimensional full-rank reference $\sigma$ and a Hermitian $K$ with $v=\operatorname{Var}_\sigma(K)>0$. For Hermitian observables define $X_c=X-\operatorname{Tr}(\sigma X)I$ and use the real covariance form

$$
\langle X,Y\rangle_\sigma
=\operatorname{Cov}_\sigma(X,Y)
=\frac12\operatorname{Tr}[\sigma(X_cY_c+Y_cX_c)],\qquad
\operatorname{Var}_\sigma(X)=\operatorname{Tr}(\sigma X_c^2).
$$

For the commuting benchmark this is ordinary covariance. The symmetrized convention also gives a real symmetric form for general Hermitian operators; an unsymmetrized covariance need not be real. It is positive semidefinite on observables and, since $\sigma$ is full rank, its kernel consists exactly of identity multiples. Thus it is an inner product on observables modulo identity shifts, or equivalently on centered observables. The theorem does not require pretending that a nonzero identity has positive covariance norm.

Let $M$ be Hermitian with $\operatorname{Var}_\sigma(M)>0$. Decompose it as

$$
M=aK+M_\perp,\qquad
a=\frac{\operatorname{Cov}_\sigma(K,M)}{v},\qquad
\operatorname{Cov}_\sigma(K,M_\perp)=0.
$$

An identity component is absorbed into $M_\perp$ and changes none of the variances or covariances. In centered form this is the orthogonal projection of $M_c$ onto $K_c$ plus its orthogonal remainder.

### 10.2. Theorem T4C and proof

**Theorem — exact alignment stability at fixed reference.** Set $W=\operatorname{Var}_\sigma(M_\perp)$. Under the preceding assumptions,

$$
\boxed{r_{KM}^2=\frac{a^2v}{a^2v+W}.}
$$

**Proof.** Bilinearity and orthogonality give

$$
\operatorname{Cov}_\sigma(K,M)=av,\qquad
\operatorname{Var}_\sigma(M)=a^2v+2a\operatorname{Cov}_\sigma(K,M_\perp)+W=a^2v+W.
$$

Substitute these into $r_{KM}^2=\operatorname{Cov}_\sigma(K,M)^2/[v\operatorname{Var}_\sigma(M)]$. The denominator is positive because both required variances are positive. Cancellation proves the identity.

If $a=0$ and $W>0$, the formula gives $r_{KM}^2=0$. If $a=0=W$, the source variance vanishes and normalized alignment is undefined. The next corollary requires $a\ne0$.

**Corollary — orthogonal contamination.** For $a\ne0$, define

$$
\eta=\frac{W}{a^2v}\ge0.
$$

Then

$$
\boxed{r_{KM}^2=\frac1{1+\eta},\qquad
\frac{1-r_{KM}^2}{r_{KM}^2}=\eta.}
$$

In particular,

$$
r_{KM}^2=1-\eta+\frac{\eta^2}{1+\eta}
=1-\eta+O(\eta^2),\qquad \eta\to0.
$$

The remainder is nonnegative and at most $\eta^2$. If the orthogonal variance is at most $\varepsilon^2$ times the aligned variance, the exact lower bound is $r_{KM}^2\ge1/(1+\varepsilon^2)$. This proves stability of the geometric alignment score against small relative orthogonal contamination at a fixed reference. It is not a dynamical stability theorem for a moving source, state or reference.

### 10.3. Summary identities: geometry and its entropy consequence

For $a\ne0$ under T4C's assumptions, the source decomposition and normalized correlation give the exact geometric identities

$$
\boxed{M=aK+M_\perp,\qquad \operatorname{Cov}_\sigma(K,M_\perp)=0,}
$$

$$
\boxed{r_{KM}^2=\frac{a^2\operatorname{Var}_\sigma(K)}{a^2\operatorname{Var}_\sigma(K)+\operatorname{Var}_\sigma(M_\perp)},}
$$

$$
\boxed{\eta=\frac{\operatorname{Var}_\sigma(M_\perp)}{a^2\operatorname{Var}_\sigma(K)},\qquad r_{KM}^2=\frac1{1+\eta}.}
$$

Adding the commuting weak-static-source assumptions of Chapter 9 gives

$$
\boxed{Q_0(M):=\lim_{J\to0,\,J\ne0}\frac{\Delta_{\mathrm{ss}}(J)}{D_{\mathrm{red}}(\phi_{\mathrm{ss}}(J))}
=\eta=\frac{1-r_{KM}^2}{r_{KM}^2}.}
$$

The first three boxes are exact covariance geometry. The last is an exact statement about a limit, not an equality for arbitrary finite $J$ or time-dependent histories. The ordinary variance fraction orthogonal to $K$ is $W/\operatorname{Var}_\sigma(M)=\eta/(1+\eta)=1-r_{KM}^2$; $\eta$ itself is orthogonal variance divided by aligned variance, not by total variance.

### 10.4. Retained information-geometric selection principle

[[_OPTIMIZATION_]]

## 11. T4D — Reduction threshold theory and universality program

### 11.1. T4D.1 — Generic alignment bound

**Theorem — leading stationary reduction error.** In the commuting thermal-reset benchmark of Chapter 9, with $a\ne0$, the weak-source entropy theorem and T4C give $Q_0(M)=\eta$. Thus

$$
\boxed{Q_0(M)\le\bar\eta\quad\Longleftrightarrow\quad
\eta\le\bar\eta\quad\Longleftrightarrow\quad
r_{KM}^2\ge\frac1{1+\bar\eta},\qquad \bar\eta\ge0.}
$$

**Proof.** Chapter 9 gives $Q_0=(1-r_{KM}^2)/r_{KM}^2$ under its nonzero-covariance and fixed-reference assumptions. T4C identifies this quotient exactly with $\eta$. Monotonicity of $1/(1+\eta)$ proves the equivalences.

This derives the dependence of leading weak-static state-reconstruction error on the source's orthogonal/aligned variance ratio. It does not derive the source operator from matter. The geometric T4C identity applies to the stated symmetrized covariance form; the entropy consequence here still requires the commuting dynamical setting and cannot be imported into an arbitrary noncommuting bath model.

### 11.2. T4D.2 — Alignment threshold theorem

**Theorem — exact asymptotic threshold.** For a prescribed $\delta>0$, define the weak-static tolerance by $Q_0(M)\le\delta$. Then

$$
\boxed{Q_0(M)\le\delta\quad\Longleftrightarrow\quad
\eta\le\delta\quad\Longleftrightarrow\quad
r_{KM}^2\ge\frac1{1+\delta}.}
$$

**Proof.** Apply T4D.1 with $\bar\eta=\delta$. This is both necessary and sufficient for the asymptotic criterion, not merely a heuristic sufficient alignment rule.

| Weak-static relative tolerance | Exact squared-alignment threshold | Decimal approximation |
|---|---|---|
| 1%: $\delta=0.01$ | $100/101$ | $0.9900990099\ldots$ |
| 5%: $\delta=0.05$ | $20/21$ | $0.9523809524\ldots$ |
| 10%: $\delta=0.10$ | $10/11$ | $0.9090909091\ldots$ |

The exact fractions define the threshold; a rounded-down decimal is not a stronger guarantee.

**Finite-source consequence with a margin.** If $\eta<\delta$, the proved limit implies that some $J_*>0$ exists such that $\Delta_{\mathrm{ss}}/D_{\mathrm{red}}<\delta$ for every $0<|J|<J_*$. To prove this, use the definition of the limit with error less than $(\delta-\eta)/2$. If $\eta>\delta$, sufficiently small nonzero sources fail the tolerance by the same argument. At $\eta=\delta$, the leading-order limit alone does not decide the finite-source inequality. A numerical value of $J_*$ requires bounds on higher-order terms. None of these stationary conclusions is an arbitrary-history certificate.

### 11.3. T4D.3 — Universality research program: open

Given matter sectors $\mathcal M_i$ with physically induced source operators $M_i$, derive the corresponding coefficients $a_i$ and contamination ratios $\eta_i$. The question is whether a specified large class has a controlled regime in which $\eta_i$ tends to zero, or instead retains nonvanishing transverse variance relative to its modular-energy component.

A limiting parameter must be identified before an arrow is interpreted as an emergence claim. For example, for a declared family indexed by $\epsilon\to0$, ask whether

$$
\eta_i(\epsilon)\to0
$$

uniformly over a specified sector class, or under an explicitly justified meaning of genericity. A genuinely nonvanishing order-one alternative can be expressed as

$$
0<\liminf_{\epsilon\to0}\eta_i(\epsilon)
\le\limsup_{\epsilon\to0}\eta_i(\epsilon)<\infty.
$$

The statement $\eta_i=O(1)$ alone is not the logical alternative to vanishing: a sequence tending to zero is also $O(1)$. Sector labels alone do not specify an asymptotic limit, and no probability measure over physical sectors is assumed here.

A derived tendency to small $\eta_i$ would support an alignment-emergence mechanism in that class. Failure of such a tendency would mean that a stringent one-coordinate reduction needs further physical restrictions, tuning, another retained direction or a higher-dimensional description. Nonvanishing contamination alone is not a proof that every physical completion requires tuning. Physical universality, generic alignment and the mechanisms determining $M_i$ remain open.

### 11.4. Descriptive alignment tiers

[[_TIERS_]]

### 11.5. Diagnostic source classes

[[_CLASSES_]]
