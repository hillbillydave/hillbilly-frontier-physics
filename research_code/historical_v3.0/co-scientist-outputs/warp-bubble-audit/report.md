# Numerical audit: a reference limit of the informational warp-bubble model

## Findings

The periodic, zero-shift limit of the paper's scalar field equation converges at second order in space. The Appendix A time update converges at **first order**, despite the methods section calling it leapfrog. Two replacement integrators recover second-order temporal convergence. These are verification results for a simplified mathematical model, not validation of superluminal propulsion, an energy-condition claim, or the paper's energy and power estimates.

At the reference end time of 1 microsecond, the analytic initial-field projection is **Q = −0.36930780161893245**. On a 64³ grid with 512 steps, the appendix update has spatial and temporal Q errors of 1.419×10⁻³ and 6.987×10⁻⁴. Their signs oppose: the combined discrepancy is only 7.199×10⁻⁴. A small total discrepancy can therefore conceal appreciable component errors.

## 1. Source and what is actually specified

Source: David E. Blackwell and Ian Beardsley (2026), [version DOI 10.5281/zenodo.20028584](https://doi.org/10.5281/zenodo.20028584), under [concept DOI 10.5281/zenodo.20028583](https://doi.org/10.5281/zenodo.20028583). Zenodo identifies publication on 4 May 2026; the PDF title page says April 2026. The local PDF was checked against Zenodo's file checksum: MD5 `4b2d26e4700418d49444a0863acad5a6`.

This audit uses §2.1–2.3, §3–5 and Appendix A, especially PDF pp. 24–28. It does not assume that the prose's numerical-method labels override the executable update printed in the appendix. The original four-million-step GPU run was **not** reproduced.

### Governing field equation inferred from Appendix A

Writing u = I_R and v = ∂u/∂t, the printed code implements the formal system

\[
\partial_t u=v,\qquad
\partial_t v=c_I^2\nabla^2u-\beta_Iv-\Omega_0^2u
-\alpha\,\mathbf N\cdot\nabla u.
\]

The appendix uses c_I = 0.3c, β_I = 300, Ω₀ = 2π, and `ADVECTION_STRENGTH = 0.05` for α. Only N_x is nonzero:

\[
N_x=-0.03c\,r(t) f_{\rm asym},\qquad
r(t)=\tfrac12[1-\cos(\pi t/0.01)]\quad(0\le t\le0.01\ {m s}),
\]

with r = 1 afterwards. The shaping function is the sum of front/rear Gaussian-like terms with amplitudes 8 and 0.05, axial lengths 200 m and 10 m, and transverse radius 50 m. The appendix clips axial distances rather than using an unbounded Gaussian on both sides.

**Dimensional ambiguity:** N_x is assigned velocity units. Consequently N·∇u has units u/s, whereas ∂²u/∂t² has units u/s². If dimensional SI variables are intended, α needs inverse-time units or the term needs a different formulation. Its numerical value alone does not resolve this. This audit does not silently substitute a material-derivative wave equation.

### Geometry and motion are prescribed

The appendix updates the center with a fixed velocity 5c and zero drive acceleration, then recomputes the shift from that center. It does not integrate a field-dependent equation of motion or solve Einstein's equations. The scalar field does not feed back into the prescribed velocity. Therefore the simulated trajectory is not an independent prediction of the field dynamics.

### Printed solver and diagnostics

| Item | Appendix implementation | Consequence |
|---|---|---|
| Laplacian | 7-point, centered second-order differences; periodic `roll` | Spatial order should approach two for smooth periodic data |
| Time update | vⁿ⁺¹ = vⁿ + Δt F(uⁿ,vⁿ); uⁿ⁺¹ = uⁿ + Δt vⁿ⁺¹ | Velocity-first Euler; generally first order, not the claimed staggered leapfrog |
| Shift term | Centered first derivative | No printed upwind bias despite the prose description |
| Coordinates | Endpoint-inclusive `linspace`, but derivative spacing L/N | Sample spacing L/(N−1) differs from stencil spacing; at N=64 the sample spacing is 1.59% larger |
| Initial field | Gaussian of amplitude 10⁻⁷ and width 30 m at x = −140 m | Not smooth across the periodic boundary without periodization |
| Energy | Integral of ½[v²+c_I²|∇u|²+Ω₀²u²]; shift-energy array set to zero | Nonnegative by construction; not a test of all relativistic energy conditions |
| Power | Numerical derivative of the energy array | An energy-change diagnostic, not independently established engine power |

The center is not wrapped into the periodic domain in the printed motion update. At its stated step size the prescribed center moves 23.4375 m per step, or **five grid cells**. A wave-equation CFL check does not by itself establish temporal resolution of that moving coefficient.

## 2. Reference problem and open implementation

Set **N = 0** and solve the damped Klein–Gordon/wave equation on a periodic cube of side L = 300 m:

\[
u_{tt}=c_I^2\Delta u-\beta_Iu_t-\Omega_0^2u,
\quad u_t(\mathbf x,0)=0.
\]

The initial field is a **centered, smooth, periodized Gaussian** of width σ = 30 m and peak A = 10⁻⁷. This changes the paper's off-center, truncated initial condition deliberately. Periodic nodes exclude the duplicated endpoint, so h = L/N is consistent with the stencil. The final time is T = 10⁻⁶ s, not the paper's approximately 0.0625 s. Short duration makes full 3-D wave refinement inexpensive and measurable; it does not test a 1 Hz resonance.

The implementation uses NumPy to diagonalize the finite-difference Laplacian in a Fourier basis. **The spatial method is still second-order finite differences**, not spectral differentiation. Each mode has

\[
\omega_{\mathbf k}^2=\Omega_0^2+c_I^2|\mathbf k|^2,
\quad
\omega_{h,\mathbf k}^2=\Omega_0^2+\frac{4c_I^2}{h^2}
\sum_{j=1}^{3}\sin^2(k_jh/2).
\]

The exact damped-oscillator solution for each continuum mode supplies an analytic benchmark. Replacing ω_k by ω_h,k supplies an **exact-in-time semidiscrete** reference. These two references isolate spatial and temporal errors without a confounded simultaneous h/Δt sweep. Overdamped and critically damped formulas are handled separately to avoid overflow or a removable singularity.

Three time integrators are tested:

- **Appendix update** — the printed velocity-first Euler algorithm.
- **Split-damping Verlet** — exact damping half-steps around velocity Verlet; second order.
- **Implicit midpoint** — the modal Cayley transform; second order. This is not explicit midpoint/Heun.

### Quantities of interest

The primary scalar is the normalized projection onto the initial field,

\[
Q(T)=\frac{\langle u(T),u(0)\rangle}{\langle u(0),u(0)\rangle}.
\]

Q is dimensionless and **signed**; negative values indicate phase reversal, not negative energy. It was selected for this verification study, not taken from a published diagnostic. The CSV also records field L² error normalized by the initial field norm and a quadratic energy. Grid L² errors compare finite-difference and continuum evolution on the same represented modes; temporal L² errors compare against exact semidiscrete evolution.

The reference energy uses the finite-difference-compatible quadratic form

\[
E_h=\tfrac12 h^3\sum[v^2+c_I^2\sum_j(D_j^+u)^2+\Omega_0^2u^2].
\]

Its exact-time balance is dE_h/dt = −β_I h³Σv². The paper instead uses centered first derivatives inside its energy diagnostic; those do not give the same discrete quadratic form as the 7-point Laplacian. Energy numbers in the supplied files are **raw model units, not calibrated joules**. A physical energy conversion is not established here.

## 3. Refinement and Richardson extrapolation

All sequences use refinement ratio r = 2. For the last three levels, with Q₁ coarse and Q₃ fine,

\[
p=\frac{\log|(Q_1-Q_2)/(Q_2-Q_3)|}{\log2},\qquad
Q_{\rm ext}=Q_3+\frac{Q_3-Q_2}{2^p-1}.
\]

The estimated fine-grid error is |Q_ext−Q₃|. The reported GCI is 1.25 times that estimate divided by |Q₃|, expressed as a percentage. It is an asymptotic indicator, **not a confidence interval**. Extrapolation is withheld for nonmonotone or unresolved sequences. All four reported sequences are monotone; the analytic errors also support the inferred orders.

### Spatial refinement, exact time integration

| N per direction | h (m) | Q(T) | Absolute Q error | Normalized field L² error |
|---:|---:|---:|---:|---:|
| 16 | 18.75000 | −0.3938007102 | 2.44929×10⁻² | 7.39580×10⁻² |
| 32 | 9.37500 | −0.3750694151 | 5.76161×10⁻³ | 1.88101×10⁻² |
| 64 | 4.68750 | −0.3707263975 | 1.41860×10⁻³ | 4.71303×10⁻³ |
| 128 | 2.34375 | −0.3696611037 | 3.53302×10⁻⁴ | 1.17874×10⁻³ |

The continuum reference uses modes through N = 128; the N = 96 versus 128 Q difference is 1.67×10⁻¹⁶. Even the N = 16 continuum projection differs from the reference by only about 6.0×10⁻¹², well below the measured finite-difference error.

### Independent temporal refinement, fixed N = 64

The semidiscrete exact-time value is Q_h = −0.3707263975163189. Steps are 64, 128, 256 and 512, giving Δt = 15.625, 7.8125, 3.90625 and 1.953125 ns. Explicit schemes pass the zero-shift highest-frequency stability check on every level; for the appendix update this is Δt²ω_h,max² + 2βΔt < 4. It is not a stability proof for the omitted variable-shift problem.

| Sequence | Observed p, last three levels | Extrapolated Q | Richardson fine error | Actual fine error | GCI (%) |
|---|---:|---:|---:|---:|---:|
| Space, N = 32/64/128 | 2.02745 | −0.3693148723 | 3.46231×10⁻⁴ | 3.53302×10⁻⁴ | 0.11708 |
| Appendix, 128/256/512 steps | 1.02034 | −0.3707135850 | 6.85848×10⁻⁴ | 6.98660×10⁻⁴ | 0.23169 |
| Split-damping Verlet | 1.99989 | −0.3707263978 | 3.32817×10⁻⁶ | 3.32790×10⁻⁶ | 0.00112 |
| Implicit midpoint | 2.00032 | −0.3707263991 | 6.65434×10⁻⁶ | 6.65589×10⁻⁶ | 0.00224 |

Spatial and temporal extrapolations have different targets: continuum Q for the former and fixed-grid Q_h for the latter. They must not be compared as if they estimated the same limit.

![Spatial and temporal convergence and comparison with the analytic solution](convergence.png)

## 4. Error budget and input sensitivity

The following budget applies to **N = 64, 512 steps, T = 1 microsecond**, not to the paper's full run. All numerical entries below are absolute dimensionless Q differences.

| Category | Magnitude | Interpretation |
|---|---:|---|
| Spatial discretization | 1.41860×10⁻³ | Exact-time finite differences minus continuum |
| Temporal: appendix | 6.98660×10⁻⁴ | Numerical minus exact-time semidiscrete |
| Temporal: Verlet | 3.32790×10⁻⁶ | Same temporal reference |
| Temporal: midpoint | 6.65589×10⁻⁶ | Same temporal reference |
| Combined: appendix | 7.19936×10⁻⁴ | Direct total discrepancy; partial cancellation |
| Combined: Verlet | 1.41527×10⁻³ | Spatial error dominates |
| Combined: midpoint | 1.42525×10⁻³ | Spatial error dominates |
| Input: c_I ±1% | 7.09294×10⁻³ | Half-range of analytic Q |
| Input: σ ±1% | 7.09197×10⁻³ | Half-range of analytic Q |
| Input: amplitude ±1% | Zero analytically | Q is normalized; computed residual 2.78×10⁻¹⁷ |
| Input: β_I ±1% | 7.12555×10⁻⁷ | Half-range of analytic Q |
| Model form: omitted shift coupling | **Unquantified** | No independent benchmark; closure/units unresolved |
| Physical energy/power conversion | **Unquantified** | No independent calibration |

The ±1% perturbations are **assumed one-at-a-time sensitivity scenarios**, not uncertainty values supplied by the paper, probabilistic intervals, or measured input errors. They are not added in quadrature. The full input CSV also records energy half-ranges in raw model units. Because Q depends strongly on the ratio c_I/σ over this short interval, similar sensitivities to these two inputs are expected. Amplitude cancels from Q but not from energy, which scales as A².

No numerical percentage is assigned to physical model-form error. Setting it to zero, or combining it with a GCI, would create unsupported precision. The zero-shift reduction and changed initial condition also prevent interpreting this budget as an error bound on the original calculation.

## 5. Analytic checks and comparison with published claims

| Check or claim | Result | What it establishes |
|---|---|---|
| Modal analytic solution vs SciPy matrix exponential | Maximum scaled vector discrepancy 3.56×10⁻¹⁵ over four under/over/critically damped cases | The analytic implementation handles the tested regimes |
| Independent real-space 16³ rolling stencil vs modal appendix update | Relative field discrepancy 5.30×10⁻¹⁶ after 128 steps | The Fourier implementation evolves the same finite-difference update |
| Undamped exact continuum energy | Relative change below 10⁻¹²; computed zero at displayed precision | Analytic energy conservation check |
| Paper displacement ≈9.37×10⁷ m over 0.0625 s | 5cT = 9.3685143125×10⁷ m | Agreement with prescribed kinematics only |
| Appendix's exact stated step count/spacing | Δt = 1.56358×10⁻⁸ s, total time 0.0625433 s | Consistent with the rounded published duration; not an independent dynamics test |
| Claimed “2π-Hz” resonance | Ω₀ = 2π rad/s is **1 Hz**; β/(2Ω₀) = 23.8732 for the uniform mode | The uniform mode is overdamped, not a sustained oscillator |
| Uniform-mode analytic evolution at 0.0625 s | u(T)/u(0) = 0.9922411063 for zero initial velocity | Monotone overdamped relaxation for this mode; no sustained 1 Hz oscillation |
| Paper ≈1.9×10⁴ J and ≈1.78×10⁷ W | No like-for-like reproduction attempted | Different initial/boundary treatment, omitted shift, diagnostic mismatch and uncalibrated units block a validation comparison |

Higher spatial Fourier modes can be underdamped because their natural frequencies include c_I|k|. The uniform-mode result does **not** imply that all modes are overdamped. It does show why rapid spatial wave oscillations are not evidence of the claimed low-frequency resonance. Ω₀ is explicitly present in the simulated equation; observing that parameter in a response would not independently derive it.

The scalar energy is a nonnegative quadratic functional. Its positivity alone neither checks Einstein constraints nor establishes the energy conditions of a spacetime stress tensor. The paper explicitly does not solve the Einstein equations.

## 6. Reproducibility and scope

`reproducibility.zip` contains the standalone NumPy/SciPy model, a README, dependency list, this report and all result files. Run the following after extracting it in an environment with the listed dependencies:

```sh
python3 reference_model.py --out results
```

The script asserts analytic-solution, real-space stencil and energy checks, then regenerates 16 refinement records, 14 error-budget entries, four sensitivity records, the verification JSON and the figure. Observed versions: Python 3.14.4, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2. Double precision is used throughout.

**Conclusion:** the simplified scalar PDE passes the stated analytic and refinement checks. The appendix's time-method label needs correction, and using a second-order time integrator reduces temporal error substantially. Physical validation remains open: it requires a dimensionally specified shift closure, consistent periodic geometry/initial data, matching raw telemetry and an independently justified connection between the scalar field, stress-energy and physical observables.
