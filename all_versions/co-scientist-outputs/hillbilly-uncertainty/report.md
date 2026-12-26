# Uncertainty propagation for the Milky Way–Draco capacity–expansion result

## Main finding

**The linked v3.3 code reproduces the headline joint χ² = 362.54, but not the model or the galaxy-by-galaxy χ² values printed in the paper.** The reproduced code fit gives MW **57.3949**, Draco **305.1490**, and total **362.54387**. The paper gives 214.73, 147.81, and 362.54.

I ran **300,000 parameter realizations**: 100,000 each for the repository's independent uniform priors, an alternative log-scale stress distribution, and local perturbations around the reproduced headline fit. These are **prior-predictive and stress-test distributions, not posterior probabilities that the theory is true or false**.

Under the repository's broad uniform distribution, **2.332%** of draws satisfy the paper's relative structural-success criterion χ² < 725.08; **97.668% fail it**. Local perturbations satisfy it **69.580%** of the time. Thus the inferred success fraction depends strongly on which parameter distribution is used. The published χ² threshold is permissive and is not an absolute goodness-of-fit test.

## 1. Which version and calculation were recovered?

The supplied DOI, `10.5281/zenodo.19531293`, is a **concept DOI**. It now resolves to a later, differently titled part of the series. The requested April 2026 paper is the original version, **10.5281/zenodo.19531294** [1]. The analysis uses that version, not the later time-dependent model.

The paper's §7 prints

\[
f(r)=\frac{\Pi_O}{E}=\frac{\Pi_0}{E_0}\left(\frac{M_b(r)}{M_0}\right)^\alpha
[1+(r/r_c)^\gamma]^{-\delta}[1+(r/r_s)^\eta]^{-\zeta}q(r)^{-\lambda},
\quad \Phi_{\rm eff}=\tfrac12(1-f),\quad v_c^2=-\tfrac12\frac{df}{d\ln r},
\]

where \(q=d\phi/d\tau\). Draco is described as an isotropic Plummer-tracer Jeans calculation (§9). The nominal vector is not supplied numerically: Appendix B lists parameter descriptions, but no best-fit values. The three correction terms \(\epsilon_1,\epsilon_2,\epsilon_3\) have no operational formulas; \(q(r)\), the mass-profile parameters, and the physical velocity normalization are also unspecified. Only five of the fourteen parameters have numerical prior bounds.

The cited companion deposit [2] links a public repository. Its actual v3.3 implementation [3], pinned to commit `2e9c3c87797fd6d3aabc2b96d618601b46935c91`, instead uses

\[
H(r)=\rho_*\{\Pi_0[1-e^{-(r/r_P)^\alpha}]+\Pi_1[1-e^{-(r/r_Q)^\alpha}]\}
[1+\eta(r/r_H)^p]\,\frac{1-\tanh[(r-r_T)/r_H]}{2}
[1+\epsilon_E e^{-(r/r_E)^2}],
\]
\[
v_{\rm halo}^2=\max(H,0),\qquad
v_{\rm MW}^2=\frac{v_f^2 r^2}{r^2+R_f^2}+v_{\rm halo}^2,
\qquad v_{\rm Draco,code}^2=v_{\rm halo}^2.
\]

These are evaluated directly in the code's numerical units, with radii in kpc and returned speeds in km/s. The physical units of several amplitude parameters are not documented. I did not insert a missing physical normalization or identify the code parameters with the paper's differently defined parameters.

**Important distinctions:**

- The source default is **learned “Foundry” MW baryons**, not the paper's fixed Sofue mass profile. The CSV baryon column is ignored in this default.
- The source's Draco χ² compares its halo circular speed directly with seven supplied “v_obs” values. It does **not** solve Jeans or predict a line-of-sight dispersion. The CSV does not establish the provenance or conversion underlying those values.
- The same source parameters are used for both galaxies, but the source fits the combined objective; it is not a strict MW-only calibration followed by a held-out Draco test.
- The source's Draco decomposition plot adds learned MW-like baryons even though its Draco χ² does not. This analysis follows the **objective**, not that plot.

### Deterministic reproduction

Using the exact source initial vector, bounds, Nelder–Mead method, and stopping settings:

| Calculation | MW χ² | Draco χ² | Joint χ² |
|---|---:|---:|---:|
| Printed April paper | 214.73 | 147.81 | 362.54 |
| Reproduced source optimizer | 57.3949 | 305.1490 | 362.54387 |
| Separate bounded-search candidate | 54.9113 | 257.6120 | 312.52331 |

The bounded search hit its iteration limit; its candidate is **not a certified global optimum**, but its lower objective demonstrates that 362.54 is not the best value accessible to this source implementation. The reproduced headline vector already places \(r_P,\alpha,R_f\) very near lower bounds and \(v_f\) near its upper bound. It does not support a claim that the solution lies deep inside the declared parameter box.

There are 21 MW and 7 Draco data values. A total χ² of 362.54 for 28 values and 14 nominal fitted parameters is not, by itself, evidence of acceptable absolute fit. No calibrated goodness-of-fit probability is assigned here because the original data provenance, covariance, and error model are not established.

## 2. Input uncertainty and provenance

### Printed-paper bounds: insufficient for the printed model

Appendix B, page 50, gives \(\Pi_0\in[10^{-4},10^4]\), \(\alpha\in[0.1,1.5]\), \(r_c\in[0.1,20]\) kpc, \(E_0\in[10^{-6},10^2]\), and \(\lambda\in[-2,4]\). It does not specify density shapes within these intervals or all remaining bounds. Those five intervals were **not silently substituted** into the different code model.

### Executable model: all fourteen source inputs

The primary ensemble follows the source stress-test implementation: mutually independent, **linear-uniform** distributions on its exact bounds.

| Input | Uniform interval | Operational role |
|---|---|---|
| ρ_star | 0.5–2 | Halo squared-speed multiplier |
| Π₀ | 0.3–2 | First capacity amplitude |
| r_P | 0.5–15 kpc | First capacity radius |
| Π₁ | 0–2 | Second capacity amplitude |
| r_Q | 0.5–15 kpc | Second capacity radius |
| α | 1–4 | Shared capacity exponent |
| η | 0–2 | Growth amplitude |
| r_H | 3–30 kpc | Growth/taper width |
| p | 0.5–2 | Growth exponent |
| r_T | 20–120 kpc | Taper location |
| ε_E | 0–0.8 | Central envelope amplitude |
| r_E | 5–40 kpc | Envelope radius |
| v_f | 100–230 km/s | Learned MW baryonic speed scale |
| R_f | 2–8 kpc | Learned MW baryonic radius |

These are author-specified **exploration distributions**, not literature-measured parameter uncertainties. Neither the paper nor the retrieved source gives a fitted covariance matrix or posterior samples. Independent inputs do not imply independent fitted uncertainties.

Two alternative distributions expose assumption sensitivity:

1. **Log-scale stress:** log-uniform ρ_star, Π₀, r_P, r_Q, r_H, r_T, r_E, v_f, R_f within the same bounds; the remaining variables stay linear-uniform. This is an analyst choice, not a literature prior.
2. **Local 10%-range stress:** independent truncated normals centered at the reproduced Nelder–Mead headline vector, with pre-truncation standard deviation equal to 10% of each parameter's full allowed range. The truncation matters at the fitted boundaries. “10%” means **10% of the range**, not 10% relative uncertainty in the parameter. This is not a Gaussian posterior approximation.

### Literature-informed Draco extension

The corrected Walker et al. table [4], visually checked on PDF page 3, supplies:

- Projected half-light radius: **0.196 ± 0.012 kpc**.
- V-band luminosity: **(2.7 ± 0.4) × 10⁵ L☉**.
- Characteristic LOS dispersion: **9.1 ± 1.2 km/s**.

Each is approximated by an independent normal distribution truncated below zero. The normal form, interpretation of ± as one standard deviation, and independence are modeling assumptions. The corrected radius is used, rather than the **221 pc** value in the earlier uncorrected table. These historical measurements provide a transparent benchmark, not a claim to the latest Draco constraint.

For the optional stellar contribution I use **M*/L_V ∼ Uniform(1,3) M☉/L☉**. This is an explicitly **assumed nuisance range**, not an uncertainty quoted by Walker et al. It is included to avoid treating Draco's stellar gravity as exactly zero. The literature dispersion draw is a comparison variable; it does not feed back into the force law or condition the parameter draws.

## 3. Model evaluation and Monte Carlo

No surrogate is needed: the source force law is algebraic. The batched implementation is numerically equivalent to the source, with a maximum tested speed difference **5.7 × 10⁻¹⁴ km/s** across 30 random parameter vectors and both data grids.

For each ensemble I draw 100,000 independent parameter vectors, compute the two source χ² values and speeds, and record empirical quantiles and threshold indicators. Seed: **19531294**. Source measurement errors are held at their CSV values in χ²; I do not add measurement noise a second time or refit each draw.

For an observationally meaningful **separate Draco diagnostic**, I interpret the source halo squared speed as \(r\,d\Phi/dr\) and place a spherical Plummer stellar tracer of projected scale \(a=R_{1/2}\) in that potential. Its global luminosity-weighted LOS second moment is

\[
\langle\sigma_{\rm los}^2\rangle_{\rm halo}
=\int_0^\infty x^2(1+x^2)^{-5/2}v_{\rm halo}^2(ax)\,dx.
\]

Adding self-gravity from a Plummer stellar population gives

\[
\langle\sigma_{\rm los}^2\rangle_{\rm stars}=\frac{\pi G M_*}{32a},
\qquad M_*=(M_*/L_V)L_V.
\]

This follows by integrating the spherical equilibrium Jeans equation and averaging over viewing direction. It is a **global moment**, not an aperture-resolved likelihood or a recovery of the unspecified printed fourteen-parameter law. The paper's isotropic assumption is retained; spherical equilibrium, an untruncated Plummer population, and no external-field or tidal terms are additional restrictions. The literature characteristic dispersion is used as an approximate global benchmark; the aperture definitions are not matched.

I use 512-point Gauss–Legendre quadrature after \(x=\tan u\). Comparing 512 with 1024 points for the first 1,000 draws of each ensemble changes halo dispersion by at most **0.000389 km/s**. A self-gravitating Plummer analytic integral is also checked. No numerical failures occurred.

## 4. Output distributions

Entries are **median [2.5th, 97.5th percentiles]**, not confidence intervals for an estimated mean.

| Output | Source uniform | Log-scale stress | Local headline-fit stress |
|---|---|---|---|
| Joint χ² | 5,762.89 [745.97, 15,233.08] | 6,849.55 [709.04, 15,152.96] | 591.99 [399.48, 1,403.09] |
| MW speed at 8 kpc, km/s | 138.34 [82.28, 205.68] | 132.21 [82.92, 206.78] | 210.94 [191.11, 221.08] |
| Draco global LOS dispersion, halo + stars, km/s | 1.083 [0.758, 1.418] | 1.102 [0.772, 1.439] | 1.198 [0.887, 1.515] |

For context, the repository MW datum at 8 kpc is 234 ± 4 km/s. The literature Draco benchmark is 9.1 ± 1.2 km/s. Under source-uniform sampling the source's Draco **circular-speed** output at 0.208 kpc is 0.0411 [0.00110, 0.4836] km/s; it must not be read as a dispersion.

The uniform-prior halo-only global Draco dispersion is 0.108 [0.0282, 0.4515] km/s. The stellar extension raises it to about 1 km/s, still well below the literature benchmark.

## 5. Failure and exceedance probabilities

| Event | Source uniform | Log-scale stress | Local headline-fit stress |
|---|---:|---:|---:|
| Structural success: joint χ² < 725.08 | **2.332%** | **2.653%** | **69.580%** |
| Structural failure: joint χ² ≥ 725.08 | **97.668%** | **97.347%** | **30.420%** |
| Joint χ² ≤ printed headline 362.54 | 0 / 100,000 | 0 / 100,000 | 0 / 100,000 |
| Extended Draco global dispersion < 6.7 km/s | 100,000 / 100,000 | 100,000 / 100,000 | 100,000 / 100,000 |
| Extended Draco dispersion ≥ an independent literature dispersion draw | 0 / 100,000 | 0 / 100,000 | 0 / 100,000 |

The 6.7 km/s cutoff is the literature mean minus twice its quoted error. The last event is a **draw-to-draw comparison**, not a Bayesian posterior predictive p-value. All probabilities are conditional on the specified model and input distributions.

Exact binomial 95% Monte Carlo intervals for structural success are **[2.239%, 2.427%]**, **[2.554%, 2.755%]**, and **[69.294%, 69.865%]**, respectively. For zero events in 100,000 draws, the **one-sided 95% upper probability bound is 2.996 × 10⁻⁵** (0.002996%); zero observed events do not establish zero probability. The CSV also supplies two-sided Clopper–Pearson intervals. These intervals quantify Monte Carlo sampling error only, not epistemic uncertainty in the chosen priors or force law.

### A deterministic inconsistency in the source bounds

The discrepancy in Draco's component χ² does not depend on Monte Carlo. Over the entire declared source box,

\[
v_{\rm Draco,code}(r)\le
\sqrt{2\cdot4\cdot1.8\,[1+2\max\{(r/3)^{1/2},(r/3)^2\}]}.
\]

This follows from the maximum amplitude, capacity, growth and envelope factors, with taper ≤ 1. Applying this deliberately loose upper speed envelope to all seven Draco data values gives

\[
\chi^2_{\rm Draco,code}\ge188.57.
\]

Therefore the printed **Draco χ² = 147.81 is impossible for this source objective and its published bounds**. This statement is restricted to the retrieved code and CSV, not every possible version of the theory. It is separate from the numerical reproduction of the joint total.

## 6. Sensitivity and interpretation

For source-uniform draws, rank sensitivity of joint χ² is dominated by learned MW baryons: Spearman correlation **−0.962 for v_f**, **+0.261 for R_f**. The code's capacity amplitudes have little influence on the joint score over this particular prior box. These are rank associations, not variance-based Sobol indices or causal effects.

Halo-only Draco global dispersion is most associated with **α (−0.467), r_P (−0.454), r_Q (−0.392)**. This is not the hierarchy claimed for the differently parameterized printed law. The supplied sensitivity table covers all fourteen source parameters and all three ensembles.

The exact source also has an amplitude degeneracy: scaling ρ_star upward while scaling both Π amplitudes downward by the same factor leaves the halo unchanged when bounds permit. Hence an absence of parameter degeneracy cannot be inferred from the code's stress histogram.

**What this establishes:** the joint headline number has an identifiable computational origin; the broad-box success volume is small under the source's own uniform measure; the reported per-galaxy decomposition is not reproduced; and the literal source halo normalization is insufficient for Draco in the separate equilibrium dispersion check.

**What remains unquantified:** uncertainty around the printed fourteen-parameter potential, a data-conditioned joint posterior, and a faithful resolved Draco Jeans fit. Those require the actual fitted printed-model vector, explicit correction and estrangement functions, physical normalizations, baryonic mass-profile uncertainties, and identified kinematic data with covariance. Assigning distributions to those missing definitions would manufacture a different model rather than propagate the published one.

## 7. Reproduction and file guide

Unpack `reproducibility_bundle.zip` and run from its root:

```bash
python3 propagate.py --n 100000 --seed 19531294 --out results
```

Python dependencies and the exact versions used are recorded in the archive's `environment.txt`; the code uses NumPy, SciPy, pandas, and Matplotlib. A frozen source/data snapshot is included. If the snapshot exists, no source download is needed. Source hashes, numerical checks, optimizer status, and seed are in `results/run_metadata.json`.

`results/draws_*.npz` contains every sampled fourteen-parameter vector, literature/nuisance inputs, and model outputs for its named ensemble. For example:

```python
import numpy as np
x = np.load('results/draws_source_uniform.npz')
print(x['parameter_names'])
print(np.quantile(x['chi2_joint'], [.025, .5, .975]))
```

`model_inputs.csv` contains bounds, the initial vector, the reproduced headline vector, and the alternative search candidate. `input_distributions.csv` records distribution choices and provenance. `curve_bands.csv` includes pointwise prediction quantiles at every repository datum. No plotted interval is a simultaneous confidence band.

## Sources

1. Blackwell, D. E. (2026). *The Hillbilly Frontier: The Storm-Chaser's Guide to the Observer-Dependent Universe*. Original April version: https://doi.org/10.5281/zenodo.19531294. Relevant pages: 16–17 (printed law), 19–23 (fits), 25–26 (stress test), 50 (parameter tables). Concept/version history: https://zenodo.org/api/records/21973023/versions.
2. Blackwell, D. E. (2026). Companion framework deposit linking the code: https://doi.org/10.5281/zenodo.19503559.
3. Author's implementation and CSV files, pinned commit: https://github.com/hillbillydave/dark_matter/tree/2e9c3c87797fd6d3aabc2b96d618601b46935c91. The README has a further, different χ² decomposition and is not used as the numerical authority; the actual objective and CSV files are.
4. Walker et al. (2009), corrected table incorporating the subsequent erratum. Table 1, Draco row, PDF page 3: https://arxiv.org/pdf/0906.0341v4. Journal DOI: https://doi.org/10.1088/0004-637X/704/2/1274; erratum: https://doi.org/10.1088/0004-637X/710/1/886. Corrected radius, luminosity, and characteristic dispersion are used as described above.
