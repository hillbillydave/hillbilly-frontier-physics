# Model specifications and comparison protocol

## Scope and source lock

The target is David E. Blackwell’s April 2026 *The Hillbilly Frontier: The Storm-Chaser’s Guide to the Observer-Dependent Universe*, version DOI [10.5281/zenodo.19531294](https://doi.org/10.5281/zenodo.19531294). The supplied DOI, 10.5281/zenodo.19531293, is a **concept DOI** whose current latest version is a different, later installment. The April PDF was read in full; its MD5 is `5b07e6ae5c0d257e6204b2c83e7e88fa`.

The operational repository is linked by the paper’s reference [7], Zenodo record 19503559. Source code and inputs are pinned to GitHub commit `2e9c3c87797fd6d3aabc2b96d618601b46935c91` in `hillbillydave/dark_matter`. This is the repository snapshot inspected here, **not a claim that it is the exact code present on the April publication date**. Hashes and URLs are in the reproducibility bundle.

The phenomenon inferred from §§7–12 is the discrepancy between baryonic Newtonian predictions and galactic rotation speeds or dwarf stellar velocity dispersions. The paper explicitly contrasts its account with dark-matter halos and MOND (§10.4, PDF p.24). “Emergent gravity” is also mentioned there, but no unique competing equation is specified; inventing one would not faithfully reconstruct the comparison. The executable representatives below are therefore a baryons-only control, an NFW dark halo, and one precisely specified spherical MOND law. Neither NFW nor MOND stands for every version of its broader framework.

## Shared conventions

- Radius: kpc; mass: solar masses; speed: km/s; potential: (km/s)²; inward acceleration magnitude: (km/s)²/kpc.
- Constants: `G = 4.30091e-6 kpc (km/s)^2 / Msun`; `c = 299792.458 km/s`.
- Signed inward acceleration is `g = dΦ/dr`. Thus `v_c² = r g`. Negative `v_c²` is retained and reported as **no real circular speed**, never replaced by an absolute value or silently clipped.
- All five accounts receive the same spherical baryonic mass profile within each experiment. No disk-versus-sphere substitution is made between accounts.
- These are static forward simulations, not N-body evolutions or observational fits.

### Synthetic systems

Both systems have a Plummer baryonic distribution:

\[
M_b(<r)=M\frac{r^3}{(r^2+a^2)^{3/2}},\quad
\rho_b(r)=\frac{3M}{4\pi a^3}(1+r^2/a^2)^{-5/2}.
\]

| System | Total baryonic mass M | Scale a | Circular-speed grid | Calibration target |
|---|---:|---:|---|---|
| Spiral-scale spherical toy | 6×10¹⁰ Msun | 3 kpc | 0.03–300 kpc, 800 logarithmic radii | 200 km/s at 10 kpc |
| Dwarf-scale spherical toy | 3×10⁵ Msun | 0.22 kpc | 0.003–30 kpc, 800 logarithmic radii | 18 km/s at 0.3 kpc |

The “spiral” toy is **not** a realistic flattened Milky Way model. The dwarf toy is **not** a fit to Draco. Values are transparent experiment-design choices, not measurements extracted from the paper.

## N: baryons-only Newtonian control

\[
\Phi_N=-\frac{GM}{\sqrt{r^2+a^2}},\qquad
g_N=\frac{GMr}{(r^2+a^2)^{3/2}},\qquad v_N^2=r g_N.
\]

No fitted parameters beyond the shared baryonic inputs. At large radius, `v ∝ r^(-1/2)`.

## D: Newtonian baryons plus NFW dark matter

Define `x=r/r_h` and

\[
\rho_h(r)=\frac{\rho_s}{x(1+x)^2},\quad
F(x)=\ln(1+x)-\frac{x}{1+x},
\]
\[
g_D=g_N+\frac{4\pi G\rho_s r_h^3F(x)}{r^2}.
\]

Nominal halo scale radii are 20 kpc for the spiral toy and 1 kpc for the dwarf toy. For each system separately, choose `ρ_s` so that `r_anchor g_D(r_anchor)=v_anchor²`:

\[
\rho_s=\frac{[v_*^2-r_*g_N(r_*)]r_*}{4\pi G r_h^3F(r_*/r_h)}.
\]

This gives approximately `5.55462e6` and `5.65254e7 Msun/kpc³`, respectively. No concentration–mass relation is imposed. The profile is untruncated for the numerical Jeans integral; this convention is declared rather than presented as a full cosmological halo model. Its asymptotic speed is proportional to `sqrt(ln r/r)`.

**Meaning of calibration:** these are illustrative equal-anchor comparisons, not best fits. NFW has a separately calibrated halo in each system; the paper-law example has a single amplitude transferred between systems. This flexibility difference precludes a model-selection ranking from the toy curves.

## M: isolated spherical MOND, simple interpolation

Choose

\[
\mu(x)=\frac{x}{1+x},\qquad \mu(g_M/a_0)g_M=g_N,
\]
\[
g_M=\frac{g_N+\sqrt{g_N^2+4a_0g_N}}2,
\quad a_0=1.2\times10^{-10}\ {\rm m\,s^{-2}}.
\]

In code, `a0 = 3702.81309779 (km/s)^2/kpc`. No anchor fitting is applied. The large-radius isolated limit is `v_inf=(GMa0)^(1/4)`.

This is a specified MOND representative, not every MOND formulation. Spherical symmetry makes the algebraic acceleration relation appropriate for this controlled comparison. No external-field effect is included. In particular, the isolated dwarf result must not be interpreted as a complete MOND prediction for a Milky Way satellite.

## H-P: the paper’s literal capacity–expansion potential

### Equations transcribed from §§7.2–7.5 (PDF pp.16–17)

\[
\Pi=\Pi_0\left(\frac{M_b(r)}{M_0}\right)^\alpha
[1+(r/r_c)^\gamma]^{-\delta},
\]
\[
E=E_0[1+(r/r_s)^\eta]^\zeta\, e(r)^\lambda,
\quad q=\Pi/E,\quad
\Phi_{\rm P}=\frac{c^2}{2}(1-q).
\]

Restoring `c²` makes the printed dimensionless potential operational in the shared units. It does not fix the sign inconsistency with the metric described below.

### Explicit assumptions needed for execution

The paper does not give a numerical best-fit vector for these equations: §8.4 points to “Table ??” and Appendix B’s table lists names, not best-fit values. Its three `ε_i` correction functions and the radial estrangement closure are unspecified. The following is therefore a **minimal, illustrative completion**, not the published best fit:

- `e(r)=(r/r0)^s`, with `r0=10 kpc`, `s=0` (constant dimensionless estrangement); any constant normalization is absorbed in `A=Π0/E0`.
- `M0=6e10 Msun`, `α=0.5`, `rc=rs=10 kpc`, `γ=η=2`, `δ=ζ=0.5`, `λ=1`.
- No unidentified `ε_i` terms are added. This is the printed base law without an invented correction.
- Calibrate **only** `A` to 200 km/s at 10 kpc in the spiral toy, giving `A=2.167562239149429e-6`; hold the same vector fixed in the dwarf toy.

Let `x=(r/rc)^γ`, `y=(r/rs)^η`, and

\[
L=\frac{d\ln q}{d\ln r}
=\alpha\frac{3a^2}{r^2+a^2}
-\gamma\delta\frac{x}{1+x}
-\eta\zeta\frac{y}{1+y}-\lambda s.
\]

The exact computational rule is

\[
g_{\rm P}=-\frac{c^2q L}{2r},\qquad
v_{\rm P}^2=-\frac{c^2q L}{2}.
\]

No Newtonian baryon force is added to H-P: the paper describes this potential itself as the total operational law. Adding such a force would be a different theory.

### Domain and consistency restrictions

1. **Inward force requires `L<0`.** With a cored baryonic mass and positive α, constant estrangement and positive transition exponents, `L→3α>0` near the center. Outward inner force is a consequence, not a numerical instability.
2. If `M_b→M` and `e` is constant, set `n=γδ+ηζ`. For `n>0`, `q∝r^(-n)` implies `v²∝r^(-n)`. The paper’s stated `n≈2` therefore gives `v∝r^(-1)`, not a flat curve.
3. The printed lapse is `g00=-q`. With the usual weak-field convention `g00=-(1+2Φ/c²)`, its geodesic potential is `c²(q−1)/2`, **the negative of the paper’s potential**. H-P follows the paper’s force prescription and does not claim a consistent relativistic completion. For the nominal calibration, `q` is also far from the weak-field value 1.
4. Section 6’s chain rule yields `g00=-E²Π` after the derivative term is set to zero, not `-Π/E`; Appendix A instead assumes a new `dξ/dτ∝E^(-1/2)` mapping. H-P treats the ratio as a postulate and does not describe it as derived by that chain rule.

## H-C: the linked v3.3 code’s halo law

The repository uses a different parameterization and never differentiates the printed ratio potential. Its squared halo speed is

\[
H(r)=\rho_*\{\Pi_0[1-e^{-(r/r_P)^\alpha}]
+\Pi_1[1-e^{-(r/r_Q)^\alpha}]\}
[1+\eta(r/r_H)^p]\,T(r)\,B(r),
\]
\[
T=\tfrac12[1-\tanh((r-r_T)/r_H)],\quad
B=1+\epsilon_E e^{-(r/r_E)^2}.
\]

Following the code, negative `H` would be clipped to zero. For the positive parameters used here none is negative. The supplied joint vector, printed to about four significant figures in `New Text Document.txt`, is:

| Parameter | Value | Computational role |
|---|---:|---|
| ρ* | 1.719 | Halo-speed-squared amplitude factor; not an identified physical mass density |
| Π0 | 1.462 | First core amplitude |
| rP | 0.5 kpc | First core transition |
| Π1 | 0.9258 | Second core amplitude |
| rQ | 1.872 kpc | Second core transition |
| α | 1 | Core shape exponent |
| η | 0.748 | Radial-growth amplitude |
| rH | 14.09 kpc | Growth scale and taper width |
| p | 1.672 | Growth exponent |
| rT | 54.04 kpc | Taper midpoint |
| εE | 0.3062 | Central envelope amplitude |
| rE | 14.85 kpc | Envelope scale |
| vf | 229.9 km/s | Learned baryonic-curve amplitude in original MW fit |
| Rf | 2.002 kpc | Learned baryonic-curve scale in original MW fit |

The code interprets `H` numerically in `(km/s)²`; the physical units of its individual multiplicative amplitude parameters are not independently defined.

**Shared-input adaptation:** set

\[
v_{\rm C}^2=r g_N+H(r),\qquad g_{\rm C}=g_N+H(r)/r.
\]

This preserves the author’s halo function exactly but replaces its fitted MW baryon curve with the same Plummer input used by all other accounts. `vf` and `Rf` are then inactive. This controlled intervention is labeled `Hybrid_code_fixed_baryons` everywhere. It is **not** the repository’s original end-to-end fit.

**Separate repository audit:** to re-evaluate the posted fit, use its original `vbar=vf r/sqrt(r²+Rf²)` for the MW and `vbar=0` for Draco, evaluating both datasets as circular-speed tables, as the source does. This audit is not mixed into the shared Jeans experiment. The code’s direct-speed treatment of Draco is not the paper’s claimed Jeans line-of-sight-dispersion procedure.

## Shared dwarf observable: isotropic Jeans projection

For the dwarf, the tracer density has the same Plummer scale `a`, with arbitrary normalization `ν=(1+r²/a²)^(-5/2)`. Assume spherical equilibrium, isotropy `β=0`, and vanishing pressure at infinity:

\[
\nu(r)\sigma_r^2(r)=\int_r^\infty\nu(s)g(s)\,ds,
\]
\[
\Sigma(R)\sigma_{\rm los}^2(R)=2\int_R^\infty
\nu(s)g(s)\sqrt{s^2-R^2}\,ds,
\quad
\Sigma(R)=\frac{4a}{3}(1+R^2/a^2)^{-2}.
\]

The implementation substitutes `s=sqrt(R²+z²)` and `z=a u/(1−u)` and integrates `u∈[0,1]`, avoiding the projection singularity. Relative quadrature tolerance is `2e-9`. Output: 60 projected radii, 0.02–2 kpc, for each account.

H-P’s dwarf force is outward below 1.378 kpc for the nominal shared vector. Its Jeans entry is therefore marked **not evaluated: outward force in tracer region** rather than advertised as a valid inward-attraction equilibrium. This is a declared admissibility criterion; it is not a claim that any formal signed Jeans integral must be negative.

No binaries, velocity membership cuts, tides, or anisotropy nuisance parameters are modeled. These must be added for observational dwarf inference.

## Interventions, sensitivity, and uncertainty

1. **Outer-radius test:** compare 30 and 40 kpc; also report 100 kpc as an explicitly extrapolative prediction.
2. **Mass intervention:** multiply baryonic mass by four at fixed size and evaluate `v(4M)/v(M)` at 30 kpc. Freeze halo density and hybrid amplitudes; do not recalibrate. This is a causal-model diagnostic, not a claim that real galaxies preserve halos while changing baryonic mass.
3. **Paper-law scan:** seed `20261117`; 512 draws with `α~U(0.1,1.5)`, `n~U(1,3)`, `rc~logU(0.1,20) kpc`, `rs~logU(0.1,40) kpc`; set `γ=η=2`, `δ=ζ=n/4`, constant estrangement, and recalibrate each positive amplitude at the spiral anchor. These are analyst-defined bounds, not the paper’s full 14-dimensional prior.
4. **NFW scan:** 64 logarithmic `r_h` values from 5 to 50 kpc; re-anchor halo density in the spiral toy for each.
5. **MOND scan:** 64 linearly spaced `a0` values from `0.8e-10` to `1.5e-10 m/s²`, without calibration.

Scan envelopes are not posterior credible intervals and are not exhaustive nuisance envelopes. Overlap means the selected observable alone is not guaranteed to discriminate those model families. Gaps outside the stated bounds are not established.

The prediction table’s `sigma_of_difference_for_3sigma` is `|prediction_A−prediction_B|/3`, in the observable’s units. It is an illustrative total-error budget for a fixed-parameter contrast, **not achieved significance**, a sample-size calculation, or a likelihood ratio. Model uncertainty and measurement covariance have not been marginalized.

## Reproduction and outputs

From the extracted bundle directory, run:

```bash
python3 run_simulations.py --output results
```

The simulation itself is offline; dependencies are NumPy, SciPy, pandas, and Matplotlib. The unmodified author source snapshot is included for function-equivalence checks, not executed as a fitting pipeline. `validation.json` records package versions and parameters. The bundle includes numeric rotation/dispersion curves, the prediction table, sensitivity draws, source inputs and provenance, and automated checks against analytic limits.

## External model references

The NFW choice follows Navarro, Frenk & White (1997), DOI [10.1086/304888](https://doi.org/10.1086/304888), [arXiv:astro-ph/9611107](https://arxiv.org/abs/astro-ph/9611107). MOND context and spherical interpolation conventions are reviewed by Famaey & McGaugh (2012), DOI [10.12942/lrr-2012-10](https://doi.org/10.12942/lrr-2012-10), [arXiv:1112.3960](https://arxiv.org/abs/1112.3960). Their bibliographic records were checked directly. The automated citation-verification service was unavailable; no automated citation-verification result is claimed. The actual implemented equations and all analyst-selected assumptions are written explicitly above.
