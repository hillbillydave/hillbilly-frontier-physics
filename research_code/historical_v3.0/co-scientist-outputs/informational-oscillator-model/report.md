# Informational-coordinate dynamics: scenario model and design search

## Main result

The paper's explicit oscillator equations reproduce its Appendix B example. A **conditional driven-oscillator design** also sustains the example amplitudes under assumed losses and ±2% natural-frequency uncertainty. The selected drive is **1.00204 Hz**, damping ratio **0.0428265**, and normalized generalized-drive amplitude **0.0901341**. These are model-space settings, not hardware specifications.

The design's exact linear steady-state amplitude ratios lie between **0.95100 and 1.04900** across the uncertainty interval. Its zero-start transient envelope is below **0.503% of target at 20 s**. Independent frequency shifts of the two modes preserve those amplitude bounds but can introduce **about 50° of quadrature error**. A moderate assumed cubic term also defeats amplitude tracking.

**No propulsion, positive-energy warp bubble, or exotic-matter-free solution is demonstrated.** The source does not determine the additional dynamics and dimensional mappings needed to test those outcomes. This study therefore searches for the paper's *oscillatory behavior*, not for a physically realizable warp drive.

## 1. System, conditions, and target inferred from the paper

**Source:** Blackwell & Beardsley (2026), DOI [10.5281/zenodo.19864167](https://doi.org/10.5281/zenodo.19864167), specifically this version, not later simulation papers. The full 30-page document was examined, including Appendices A and B. No empirical time series or calibration data are supplied; this is a theoretical scenario study, not a fit.

| Item | Interpretation used here | Source/status |
|---|---|---|
| System | Two small informational-coordinate perturbations, radius-related q_R and shift-profile-related q_B | Eqs. 13 and 19; Appendix B.1–B.2 |
| Baseline dynamics | Independent conservative harmonic oscillators | Explicit equations in the paper |
| Time scale | tau_0 = 1 s; omega_0 = 2π rad/s; f_0 = 1 Hz | Eq. 4 and §2.4 |
| Reference initial state | q_R=.01, q_B=0, dq_R/dt=0, dq_B/dt=.005 omega_0 | Appendix B.3 |
| Reference target | q_R=.01 cos(2πt), q_B=.005 sin(2πt) | Appendix B.4–B.5 |
| Adjustable in the baseline | Initial amplitudes and phase; the chosen time anchor | Mathematical inputs, not demonstrated experimental controls |
| Added controls | Sinusoidal generalized forcing and effective viscous damping | Explicit modeling assumptions; no actuator or loss mechanism specified |
| Excluded outcomes | Velocity, thrust, travel distance, physical power, stress-energy compliance | No identified coordinate-to-observable map or usable dimensional calibration |

Coordinate amplitudes retain **arbitrary/unresolved coordinate units**. If q_R is later defined in meters, its target becomes 1 cm; that interpretation is not assumed here. The functional I_B[N^i] in Eq. 17 is unspecified, so a q_B amplitude cannot be converted to a velocity modulation. The appendix's background choices r_b=1 m and v_s=.1c do not provide such a conversion.

**Added engineering requirements:** target amplitude within ±5% in steady state, drive frequency within 1% of 1 Hz, relative phase −90° within 5°, and a separate start-up transient envelope below 2% of target after 20 s. The amplitude search uses ±4.9% as a numerical guard band. The phase requirement is guaranteed only for identical mode transfer functions, including common-mode frequency drift. These tolerances and the ±2% uncertainty interval are assumptions, not claims from the paper. The steady amplitude and transient tolerances are separate: their sum is not guaranteed to remain below 5% at exactly 20 s.

## 2. Model and derivation

### Paper-faithful baseline

For j in {R,B},

$$\ddot q_j+\omega_0^2q_j=0,\qquad \omega_0=2\pi\ {\rm rad\ s^{-1}}.$$

This follows from the reduced quadratic Lagrangian L_j=M_j(dq_j/dt)^2/2−M_j omega_0² q_j²/2, for any positive generalized inertia M_j. The trajectory depends only on stiffness/inertia, not their separate values. The paper's example has the exact cosine/sine solutions above. Reproducing the frequency verifies the solver; it does not independently derive a frequency already entered as a coefficient.

### Parameterized control extension

Define x_j=q_j/A_j, where A_R=.01 and A_B=.005. The simulation evolves

$$\ddot x_j+2\zeta\omega_j\dot x_j+\omega_j^2(x_j+\eta x_j^3)+\epsilon\omega_0^2(x_j-x_k)
=\omega_0^2a\cos(\omega_dt+\phi_j),$$

with phi_R=0, phi_B=−π/2, and omega_j=n_j omega_0. The search sets eta=epsilon=0. All driven scenarios start at rest; free scenarios use the Appendix B initial state. Dots refer to seconds along the chosen reference worldline. Identifying reference proper time with the simulation time is an assumption, not an evolved relativistic clock calculation.

The damping/forcing structure is the standard generalized mass–spring–damper equation [4]. The cubic term follows the Duffing structure in Appendix B.9, but its coefficient is uncalibrated. Here eta is the cubic/linear force ratio at |x|=1. It is **not** numerically equal to the paper's dimensionful lambda_NL. For epsilon=0, lambda_NL,j = omega_j² eta/A_j² in the corresponding q_j equation. The optional symmetric coupling is defined in normalized coordinates, with equal normalized generalized inertias; it is not a derived spacetime coupling.

The normalized mathematical energy for uncoupled free linear modes is

$$\mathcal E=\tfrac12\sum_j[(\dot x_j/\omega_0)^2+x_j^2].$$

It is a dimensionless verification quantity, **not joules or gravitational energy**. With positive eta and epsilon, the analogous generalized mechanical energy gains nonnegative quartic and coupling terms. This is bounded finite-dimensional oscillator mechanics, not a test of relativistic energy conditions.

### Why this is not a first-principles warp solver

The retained equations are the paper's explicit reduced ODEs. Their coefficients are not recovered from a solved informational geometry. The metric, constraints, stress-energy, and dimensional conversion factors needed for a closed field model are incomplete or inconsistent as stated; see §5. No BSSN/ADM system, Einstein constraint solver, or spacecraft trajectory is silently supplied.

## 3. Design search

For the linear model let r=omega_d/omega_0 and n=omega_n/omega_0. The exact steady-state normalized amplitude is

$$|x|_{\rm amp}=\frac{a}{D(n)},\qquad D(n)=\sqrt{(n^2-r^2)^2+(2\zeta nr)^2}.$$

The transfer phase is evaluated with atan2: arg H=−atan2(2 zeta n r,n²−r²), avoiding phase-branch ambiguity. Identical transfer functions preserve the forcing phase difference.

**Objective:** minimize a, equivalent to minimizing squared generalized forcing for fixed coordinate target scales. This is **not a minimum-power claim**. Search bounds are zeta=.001–.3 and r=.95–1.05; the selected candidate also satisfies the stated ±1% frequency requirement.

For n in [.98,1.02], D² is a quadratic function of n². Its maximum is at an endpoint; its minimum is at an endpoint or n²=r²(1−2 zeta²). Thus the amplitude constraints are checked across the **continuous interval**, not just sampled uncertain frequencies:

$$.951D_{\max}\le a\le1.049D_{\min}.$$

A conservative homogeneous-transient bound adds the 20 s constraint. Nine SLSQP starts were attempted; two reported feasible convergence to the selected candidate. This is a numerically selected constrained candidate, **not a proof of global optimality**. A feasibility/cost map is shown in `design_search.png`. An additional 2,001-point uncertainty sweep and exact transient coefficients verify the result.

| Selected quantity | Value | Interpretation |
|---|---:|---|
| Damping ratio zeta | 0.0428264995 | Assumed controllable effective loss |
| Drive frequency | 1.0020395033 Hz | About 0.204% above reference |
| Normalized drive a | 0.0901340813 | RHS in normalized equation is omega_0² a |
| q_R generalized acceleration amplitude | 0.0355835090 coordinate units/s² | omega_0² A_R a |
| q_B generalized acceleration amplitude | 0.0177917545 coordinate units/s² | omega_0² A_B a |
| Steady amplitude ratio over uncertainty | 0.95100016–1.04899982 | Applies separately to both modes |
| Worst analytic transient envelope at 20 s | 0.00502943 of target | Maximum over both forcing phases and sampled uncertainty |

A steady resonant response requires external generalized work to replace damping losses. A conservative initial-state solution needs no sustained input in this mathematical model, but has no attracting amplitude and is not a disturbance-rejection mechanism.

## 4. Scenario comparison

The time-domain values below are sinusoidal fits over 30–40 s; they can retain small start-up errors. They are not asymptotic guarantees for free decay or secular growth. The exact transfer-function bounds above are the design test for steady response.

| Scenario | Radius-coordinate fitted amplitude | Bubble-coordinate fitted amplitude | Quadrature error | Interpretation |
|---|---:|---:|---:|---|
| Paper free baseline | .010000 | .005000 | ~0° | Reproduces Appendix B |
| Free with zeta=.05 | 2.50e−7 | 1.22e−7 | Not useful after decay | Target disappears without replenishment |
| Resonant drive, zero loss, a=.04 | .043982 | .021992 | Not a stationary response | Secular growth; finite-window fit is not a steady amplitude |
| Nominal-only tuning, zeta=.02, a=.04 | .009869 | .004934 | .030° | Near target nominally; fails uncertainty test |
| Selected design, nominal frequency | .010489 | .005244 | .0005° | Meets added target |
| Selected, both natural frequencies .98 Hz | .009510 | .004755 | −.0002° | Meets target |
| Selected, both natural frequencies 1.02 Hz | .009511 | .004755 | −.0002° | Meets target |
| Selected + hardening eta=.2 | .007577 | .003788 | .0008° | About 24% under target |
| Selected + .98/1.02 Hz mode splitting | .009510 | .004755 | 49.98° | Amplitudes pass; phase fails |
| Selected + epsilon=.05 coupling | .004746 | .005843 | 33.34° | Amplitude and phase fail |

Nominal-only tuning has an exact amplitude-ratio range of roughly **0.696–1.000** over ±2% frequency uncertainty. Its apparent nominal success is therefore misleading.

**Figures:** `scenarios.png` compares free, lossy, resonantly driven, and uncertainty-endpoint trajectories. `design_search.png` shows the amplitude uncertainty response and feasible search region. `stress_tests.png` shows how unmeasured nonlinearity, mode splitting, or coupling changes the result. Unit-circle motion in its phase portrait is the normalized quadrature target.

**Interpretation:** matching the two frequency responses is necessary for quadrature; merely giving each coordinate a 1 Hz reference is insufficient. The design remains conditional on the linear uncoupled model. The nonlinear and coupling stress cases are assumptions used to expose model-form sensitivity, not estimated properties of ODIM-U.

## 5. Source audit: parameters not used as physical calibration

1. **Angular versus cyclic frequency.** Eq. 4 and §2.4 correctly imply omega_0=2π rad/s and f_0=1 Hz. The title's “2π-Hz” is not used as a cyclic frequency.
2. **Conflicting force formulas.** The abstract and prose use hc/tau_0². The printed Eq. 1 instead gives h/(c tau_0²), confirmed visually on PDF page 5. The latter has force units and gives **2.2102191e−42 N**. The former has units kg m³/s⁴, not force. The dimensionless Planck-force identity works with h/(c tau_0²), not hc/tau_0².
3. **Inertia/coupling matching is not usable.** Eq. 14 equates ell m_eff with F_n/omega_0² and hc/(4π²). Using the printed force, these are **5.5985504e−44 kg m** and **5.0317261e−27 J m**, respectively: different dimensions. Also, substituting the stated k=F_n/ell into omega_0²=k/(ell m_eff) gives ell² m_eff=F_n/omega_0², not the stated ell m_eff relation. No absolute generalized inertia or energy scale is inferred from this matching.
4. **Proper-time dimensions.** If I_R is a radius and ell is a length, ell²(dI_R)² does not have units of time² in Eq. 11. A normalization or conversion coefficient is missing. Appendix B's ell and Lambda prescriptions also do not define consistent SI lengths as written. They are excluded from calibration.
5. **Constant informational metric does not generate the asserted curvature.** For the exact product metric in Appendix A.1, gamma_ab=diag(ell²,Lambda²) with constant coefficients is intrinsically flat. Sinusoidal coordinate trajectories alone cannot make its intrinsic Ricci scalar nonzero. Additional coordinate dependence or specified cross terms are needed to derive the asserted restoring curvature or Appendix A.7.
6. **Fixed radius norm versus radius oscillation.** With I_R=F(R_mu R^mu), the pointwise exact fixed-norm constraint R_mu R^mu=−ell_0² in §7 fixes I_R. Nonzero radius-coordinate oscillations require relaxing or reinterpreting that constraint. The ODE baseline retains the separately stated small-oscillation equations; it is not derived from the simultaneously enforced fixed-norm action.
7. **Energy-condition inference is insufficient.** Adding a positive oscillator kinetic expression to one projected energy density does not prove a tensor inequality for every timelike observer. Nor does negative energy density alone establish a specific null contraction. Appendix A.7's displayed cosine term averages to zero by itself, so its asserted nonzero mean requires additional specified terms. No reported density in kg/m³, including Appendix B's value, is reproduced as a validated result.

These issues change which outputs can be trusted: coordinate trajectories and dimensionless sensitivity are calculable; a physical warp-energy advantage is not. Santiago, Schuster & Visser [5] independently explain why positivity for selected observers is not enough to establish WEC/NEC compliance in standard-GR warp geometries. Their result is not automatically a theorem about an unspecified higher-dimensional completion.

## 6. Verification and uncertainty

- **Analytic benchmark:** maximum normalized-coordinate error against the exact free cosine/sine solution was **1.53e−9** over 40 s.
- **Conservation:** maximum absolute normalized-energy drift in the free benchmark was **5.73e−10**; initial normalized energy is 1.
- **Tolerance check:** tightening DOP853 from rtol=1e−9/atol=1e−11 to 1e−11/1e−13, with smaller maximum steps, changed the selected trajectory by at most **1.21e−9** in normalized state components.
- **Uncertainty:** ±2% is an assumed bounded natural-frequency variation, not a data-derived confidence interval. Exact amplitude extrema support the continuum check. The transient maximum is additionally sampled at 2,001 frequencies.
- **Dominant limitation:** unknown model form, dimensional calibration, and actuator physics, not numerical integration error. No statistical parameter-identification uncertainty can be estimated from this paper alone.

## 7. Files and reproduction

`parameters.csv` gives each parameter's value, units, status, source location, and URL. `scenario_metrics.csv` gives the ten scenario definitions, fitted amplitudes, phase errors, peaks, and separate amplitude/phase pass indicators. A scenario passing the amplitude flag may still fail phase; neither flag tests propulsion. `time_series.csv` contains 80,010 rows of scenario, time in seconds, both coordinates, and both coordinate velocities. `design_and_checks.json` records the selected design, exact-response checks, numerical diagnostics, and package versions.

The code bundle contains `model.py`, the report, the sourced parameter table, full numerical outputs, figures, and a reproduction README. With Python, NumPy, SciPy, pandas, and Matplotlib available, run:

```bash
python3 co-scientist-outputs/informational-oscillator-model/model.py
```

When extracted elsewhere, run `python3 model.py`; generated outputs always go beside the script. No network access, fitting dataset, or hidden app state is required. The source PDF is not redistributed in the bundle. The Zenodo metadata labels the record CC-BY-4.0, while its description and PDF state a separate peaceful-use license; consult the authors before redistributing their document. The downloaded PDF's MD5 matches the repository checksum recorded in the reproduction README.

## 8. What would enable a physical design search

A next physical model needs a dimensionally consistent action and informational metric, an explicit I_B[N^i] map, and a constraint treatment that permits the intended radius degree of freedom. It also needs a physical actuation/measurement model and stress-energy calculation for a solved geometry. Measured or independently derived damping and nonlinear coefficients would then allow calibration rather than assumed scenario ranges. Until those are available, optimizing ell, Lambda, v_s, or input watts would assign physical meaning the current equations do not establish.

## Sources and provenance

1. **Named source paper:** D. E. Blackwell & I. Beardsley (2026), *Informational Geometry, the 2π-Hz Resonance, and Warp-Drive Dynamics Without Exotic Matter*. [Version DOI](https://doi.org/10.5281/zenodo.19864167). Oscillator equations and Appendix B amplitudes are taken directly from this document; inconsistent SI coupling quantities are not used.
2. **External constants, verified directly:** NIST, 2022 CODATA, [Planck constant](https://physics.nist.gov/cgi-bin/cuu/Value?h), h=6.62607015e−34 J s exactly.
3. **External constants, verified directly:** NIST, 2022 CODATA, [speed of light](https://physics.nist.gov/cgi-bin/cuu/Value?c), c=299792458 m/s exactly.
4. **External mechanics source, verified directly:** P. Dourmashkin, MIT OpenCourseWare / Physics LibreTexts, [§23.6 Forced Damped Oscillator](https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Classical_Mechanics_(Dourmashkin)/23%3A_Simple_Harmonic_Motion/23.06%3A_Forced_Damped_Oscillator). Its standard equation and amplitude denominator support the linear extension. Phase is derived here from the complex transfer function rather than copied from the page's phase discussion.
5. **External literature, found through CiteRight and metadata checked with OpenAlex:** J. Santiago, S. Schuster & M. Visser (2022), *Generic warp drives violate the null energy condition*, Physical Review D 105, 064038. [DOI](https://doi.org/10.1103/PhysRevD.105.064038); [open PDF](https://arxiv.org/pdf/2105.03079). Supports the all-observer energy-condition limitation, not the oscillator parameter values. CiteRight's combined search did not yield a suitable direct driven-response reference; the mechanics source above was checked separately. The Duffing structure is already explicit in the named paper, so no external fitted Duffing coefficient is claimed.
