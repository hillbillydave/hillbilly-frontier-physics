# Equation audit and discrepancy list

## Scope and principal finding

The principal algebraic signs in the printed field equation, shift definition, restoring term, and half-cosine ramp are internally consistent. The largest discrepancies concern what the numerical definitions imply: the uniform mode is overdamped, the shape is not localized or periodically recentered, and the energy/power diagnostics do not establish an external activation-power requirement.

A zero-shift control of the appendix's discrete recurrence reproduces the quoted startup slope **to 0.024%**. This is a direct numerical counterexample to interpreting that slope alone as evidence of resonance capture or the energetic cost of establishing moving geometry. It is not a reproduction of the entire variable-shift simulation.

**Source:** Blackwell & Beardsley, *Three-Dimensional Simulation of Informational Warp-Bubble Dynamics: A Numerical Exploration of the ODIM-U / Beardsley Unified Framework* (2026). [Concept DOI](https://doi.org/10.5281/zenodo.20028583); [audited version DOI](https://doi.org/10.5281/zenodo.20028584). The 31-page PDF's MD5, `4b2d26e4700418d49444a0863acad5a6`, matches the Zenodo record. All pages were inspected, including the appendix. Page numbers below refer to printed PDF pages. The signs on pp.25 and 27 were checked visually against the page images.

**Deliverable:** `equation_audit.ipynb` contains an equation inventory, SymPy transcriptions, derivations, numerical checks, and nearby-case proofs. It executes **69 assertions without errors**. Sixteen assertions explicitly verify counterexamples/discrepancies; the assertion count is not a claim that all paper statements passed. `check_results.json` records each check and the numerical metrics.

**Limits:** No full four-million-step variable-shift run, curvature eigenproblem, extended-manifold geodesic calculation, or spacetime energy-condition calculation was performed. The notebook exactly diagonalizes the zero-shift discrete recurrence and independently checks it against 20 direct 64³ stencil steps. Values called energy or power below are **code units** unless an additional physical normalization is supplied.

## Key equations and checks

Let u = I_R, v = u_t, C = 299,792,458 m/s, c_I = 0.3C, Ω = 2π s⁻¹, β = 300 s⁻¹. Appendix A specifies α = 0.05 as `ADVECTION_STRENGTH`; its units need clarification.

1. **Field evolution, §2.1 p.5 and A.1 p.27:**
   
   u_tt = c_I² Δu − βu_t − Ω²u − α N·∇u.
   
   With N_x = −v_design e(t)f, its last term is **+αv_design e(t)f u_x**. There is no sign discrepancy in this substitution. The operator acts in the acceleration equation, not a first-order transport equation.
2. **Shape and ramp, §§2.2,4 and A.1 p.25:**
   
   f = A_f exp(−r_f²) + A_r exp(−r_r²), with clipped axial offsets; e(t) = [1 − cos(πt/T_r)]/2 on [0,T_r], then 1. Both ramp endpoint values and slopes verify exactly. The front exponential has a minus sign in the printed PDF; its loss in text extraction is not a manuscript error.
3. **Velocity-first step, A.1 p.27:**
   
   vⁿ⁺¹ = vⁿ + Δt[c_I²Δ_huⁿ − βvⁿ − Ω²uⁿ − αNⁿ·D⁰uⁿ]; uⁿ⁺¹ = uⁿ + Δt vⁿ⁺¹.
   
   The notebook derives its amplification matrix, determinant, trace, and zero-shift stability condition. Its damped implementation is first order in time.
4. **Diagnostic, A.1 pp.27–28:**
   
   ε_I = ½[v² + c_I²|D⁰u|² + Ω²u²], E = Σ ε_I ΔV, ε_N = 0, P = gradient(E,t), T00_info = ε_I/C².
   
   Nonnegativity follows from the definition. Its central-gradient energy is not the semidiscrete energy paired with the three-point Laplacian.
5. **Kinematics, §2.3 and A.1 pp.26–27:**
   
   xⁿ⁺¹ = xⁿ + 5CΔt, starting at −140 m. This trajectory is independent of the field and shape.

## Discrepancies requiring substantive changes

### D01 — Damping does not support the claimed uniform 1 Hz oscillation

**Location:** §5.2 p.12, “rapid approach to steady oscillation”; §6 p.13, “this resonance emerges from the dynamics rather than being imposed”; parameters p.24.

**Finding:** The zero-shift uniform mode obeys q″ + 300q′ + (2π)²q = 0. Its roots are **−0.1316525 s⁻¹** and **−299.8683475 s⁻¹**, both real. It is overdamped, with a slow decay time of 7.596 s; there is no damped uniform 1 Hz oscillation. Nonzero spatial modes can oscillate, but the lowest nonzero continuum mode on the stated 300 m domain is about **299,792 Hz**, not 1 Hz. The restoring coefficient Ω is explicitly supplied to the code, not determined by a curvature eigenproblem in this paper.

**Status/confidence:** Demonstrated discrepancy; high. This does not rule out a differently forced, coupled, or parametrized model.

**Change:** Replace the steady-1-Hz-resonance interpretation for this parameter set with a damped-field interpretation. Add a mode-resolved frequency measurement and an independent curvature-eigenvalue derivation before claiming emergent resonance. If underdamped uniform motion is intended, β must satisfy β < 2Ω ≈ 12.566 s⁻¹; this changes the model and requires a new run.

### D02 — The reported startup slope also appears without shift or geometry forcing

**Location:** §5.3 p.12, startup “corresponding to resonance capture and the rapid shaping of the asymmetric bubble geometry”; A.1 pp.27–28.

**Finding:** Using the printed initialization, grid, operators, timestep, sampling stride, and velocity-first recurrence, but setting the field's shift coupling to zero:

| Quantity | Reproduced value |
|---|---:|
| Energy before any update, central-gradient diagnostic | 17,412.98544 |
| First logged energy, after one update | 19,285.90123 |
| Next logged energy, after 10,001 updates | 22,068.41651 |
| First one-sided telemetry slope | **17,795,778.05 per second** |
| Difference from the quoted 17,800,000 | **0.0237%** |

The initial diagnostic increases 10.76% in one step even though the shift envelope is zero. The zero-shift control needs no moving geometry or resonance capture to produce the quoted startup slope. This control isolates an alternative numerical origin; it does not establish the exact partition of effects in the full variable-shift run.

**Status/confidence:** Demonstrated control; high.

**Change:** Add this zero-shift control beside the original result. Report startup as a sampled diagnostic dE/dt until a consistent energy budget, time/mesh convergence, and external-work calculation identify a physical activation requirement.

### D03 — Central-gradient energy does not match the evolved Laplacian

**Location:** A.1 pp.25,27, gradient, Laplacian, and `eps_I` definitions.

**Finding:** The three-point Laplacian has symbol −4 sin²(θ/2)/h², but the squared central gradient has symbol sin²θ/h². Their positive magnitudes differ by cos²(θ/2). At θ = π, the central gradient is zero while the Laplacian is nonzero. The compatible semidiscrete stiffness energy uses forward/face differences, by periodic summation by parts. At the printed initial state, that energy is **27,629.29550**, versus **17,412.98544** for the central-gradient diagnostic.

**Status/confidence:** Exact operator discrepancy; high. This does not mean either sum of squares becomes negative, and it does not by itself prove monotonicity of a fully time-discrete alternative energy.

**Change:** Use a stencil-compatible energy for the semidiscrete budget and derive the fully discrete energy behavior separately. Retain the old diagnostic only with its different spectral weighting stated.

### D04 — “Advection” is acceleration drift, with an unspecified inverse-time scale

**Location:** §2.1 p.5 and A.1 p.27: `adv_term = -(N_x * I_R_x + ...)`, followed by addition to `I_R_ddot`.

**Finding:** N·∇u has units u/s, whereas u_tt has units u/s². Thus α must have units s⁻¹ if N is in m/s. The code gives α = 0.05 without explaining this time scale. Even with those units assigned, the equation is a second-order wave equation with a first-spatial-derivative force, not the first-order transport equation u_t + N·∇u = 0. Its constant-shift dispersion is s² + βs + K + iαNk_x = 0. It cannot be interpreted as ordinary coordinate transport without a derivation.

**Status/confidence:** Dimensional/operator discrepancy; high, conditional on the dimensional quantities printed in the paper. The main text's generic advection placeholder alone is not the target of this criticism; the concrete appendix implementation is.

**Change:** State α's units and derive this force term, or derive and implement a chosen transport/material-derivative formulation. Do not merely replace it with a convective derivative without accounting for the extra terms that formulation produces.

### D05 — Shape center leaves the nonwrapped grid before the ramp turns on

**Location:** periodic-boundary description p.7; moving-center update and shaping pp.25–27.

**Finding:** The field stencils are periodic, but the moving center is neither wrapped nor converted to a minimum-image displacement. It passes the right grid edge at **1.93467×10⁻⁷ s**, after **12.37 timesteps**. At that time the half-cosine envelope is only **9.24×10⁻¹⁰**. For the rest of the run all axial grid points are behind the center; the clipped shape becomes independent of x. The appendix therefore does not implement a localized bubble repeatedly translating through a periodic field grid.

**Status/confidence:** Demonstrated implementation discrepancy; high.

**Change:** Keep an unwrapped trajectory for reporting, but separately compute a wrapped center/minimum-image geometry for a periodic model, or use a documented comoving/nonperiodic domain. Revisit the 200 m front scale on a 300 m periodic domain when choosing that geometry.

### D06 — Clipped Gaussian offsets produce plateaus and derivative jumps

**Location:** §§4.1–4.3 pp.9–10; A.1 p.25.

**Finding:** On axis, the coded limits are f(−∞) = **8.01839397**, f(0) = **8.05**, and f(+∞) = **2.99303553**. The function does not decay to zero ahead of or behind the center. Clipping also gives derivative jumps at x−x₀ = L_front and −L_rear, although the function itself is continuous and its derivative is continuous at the center.

**Status/confidence:** Exact limiting-case discrepancy with localized/fully smooth Gaussian-tail language; high.

**Change:** State the actual plateau geometry, or replace it with an explicitly localized smooth asymmetric profile and rerun. A change to the profile is a model change, not a sign correction.

### D07 — Prescribed translation cannot establish geometric propulsion or geodesicity

**Location:** §2.3 p.6 explicitly prescribes 5c; §4.5 p.11 and discussion pp.13–14 attribute the translation to the geometry.

**Finding:** The trajectory update uses only the prescribed velocity/acceleration and Δt. Setting the field, shift, or asymmetry to zero leaves the trajectory unchanged. The source does acknowledge that the velocity is imposed; the discrepancy is the stronger causal interpretation, not an undisclosed prescription. No extended metric and corresponding geodesic residual are evaluated in this simulation paper.

**Status/confidence:** Proven implementation independence; high. Geodesicity and local causal claims remain unverified, not disproved by this audit.

**Change:** Describe the run as field evolution under prescribed kinematics. Add a metric-based trajectory equation and evaluate its residual before interpreting the imposed motion as a dynamical or geodesic result.

### D08 — Sum-of-squares positivity is not an energy-condition proof

**Location:** §5.3 p.12, discussion pp.13–14, diagnostic pp.27–28.

**Finding:** ε_I ≥ 0 follows algebraically for real arrays and the chosen positive coefficients. ε_N is set identically to zero. The printed console test checks positivity of the integrated energy, not every local density or contractions with all timelike/null directions. The sum-of-squares diagnostic does not provide the projected stress tensor or the spacetime energy-condition calculation needed for the stronger no-exotic-matter conclusion.

**Status/confidence:** Verified scope mismatch; high. The paper explicitly acknowledges the lack of full spacetime-metric evolution, which limits rather than resolves this inference.

**Change:** Restrict the conclusion to nonnegativity of the chosen scalar diagnostic. Add the relevant stress tensor, metric/projection conventions, and observer-direction tests before claiming satisfaction of energy conditions.

### D09 — Small dE/dt is not proof of self-sustaining nonzero motion or supply power

**Location:** §5.3 p.12, “the bubble becomes dynamically self-sustaining”; reactive-energy discussion p.17; `power_arr` p.28.

**Finding:** For a smooth zero-shift periodic solution, the notebook derives E′ = −β∫u_t² ≤ 0. The only stationary field for Ω > 0 is zero. Thus an unforced model can approach small dE/dt by losing its dynamical field energy, without establishing a nonzero self-sustained resonance. With shift present, E′ additionally contains −α∫u_t N·∇u, which can have either sign. The code computes **+dE/dt**. This is the rate of change of its selected stored-energy diagnostic, not an electrical input-power balance; if one means the positive magnitude of pure damping loss, that is **−dE/dt** in the zero-shift continuum case.

**Status/confidence:** Derived sign and interpretation discrepancy; high for the stated limiting case, not a monotonic-energy theorem for the full implemented scheme.

**Change:** Label the plotted quantity as signed stored-energy rate. Add separate work-input, dissipation, and boundary-flux terms to make a supply-power claim. Demonstrate persistent nonzero oscillation independently of a small power tail.

## Discretization and scale discrepancies

### D10 — Damped temporal update is first order as printed

**Location:** “explicit, staggered leapfrog integrator” p.7; initialization p.26; update p.27.

**Finding:** The appendix initializes v = 0 and then applies a full velocity-first step with explicit damping. For a damped mode with same-time initial data, its amplification matrix differs from the exact matrix exponential at order Δt²; measured global orders are **1.0020, 1.0010, 1.0005** under timestep halving. A velocity-first undamped wave scheme can be interpreted as staggered leapfrog with appropriate half-step data, so the update ordering alone is not sufficient to reject that interpretation. The explicit damping and initialization are the demonstrated issue here.

**Status/confidence:** Verified convergence/accuracy discrepancy; high.

**Change:** State the actual time levels, initialize any half-step velocity consistently, and either describe first-order damping or use a documented second-order damping integration. Confirm order with a manufactured or exact damped-wave solution.

### D11 — Printed derivative is central, not upwind or directionally split

**Location:** p.7, “directionally split scheme with explicit upwind bias”; gradient and update pp.25,27.

**Finding:** The implemented gradient is (u[j+1]−u[j−1])/(2h), independent of shift sign, and all spatial terms enter the same acceleration update. There is no upwind stencil or directional splitting in the printed appendix.

**Status/confidence:** Direct code/prose discrepancy; high.

**Change:** Replace that methods description with the central-gradient acceleration coupling actually implemented, or supply the intended upwind/split code and its stability analysis.

### D12 — Coordinate spacing differs from stencil spacing

**Location:** A.1 p.24.

**Finding:** `dx = Lx / Nx` gives **4.6875 m**, whereas endpoint-inclusive `linspace(-150,150,64)` has spacing **4.76190476 m**. Their ratio is **64/63 = 1.015873**; a physical-coordinate first derivative inherits that factor and a second-derivative scale differs by its square. Periodic rolls also treat the two distinct endpoint samples as neighboring points across the wrap. The printed initial Gaussian has an approximately **9.40×10⁻⁸** jump across that boundary, comparable with its peak.

**Status/confidence:** Exact grid discrepancy; high.

**Change:** Use endpoint-exclusive periodic coordinates with h = L/N. Separately use a smooth periodic initial field, or state and convergence-test the intended boundary-discontinuous periodic extension.

### D13 — 0.03c is a parameter, not the peak shift magnitude

**Location:** §§2.2,4.4 pp.6,10; parameters p.24 and unnormalized shape p.25.

**Finding:** f(0) = 8.05, so the continuum/on-axis unnormalized peak at full ramp is |N_x| = **0.2415c**, not 0.03c. The finite transverse mesh need not attain that exact peak. This value is still subluminal, so it does not contradict a subluminal bound by itself. The “mild normalization if needed” step listed on p.10 is absent from the appendix.

**Status/confidence:** Exact normalization-factor discrepancy; high.

**Change:** Distinguish the multiplier v_design from the peak shift and report measured maxima, or normalize f explicitly and rerun.

### D14 — Angular-frequency wording and bubble-radius count need correction

**Location:** “2π-Hz” throughout; contextual scale statement p.13; R_bubble p.24.

**Finding:** Ω = 2π rad/s means **1 Hz** and a 1 s undamped natural period. The stated run covers about 0.0625 such periods, as the discussion itself correctly notes; its period-count statement should not be counted as an additional frequency error. The printed parameters give total integration time **0.06254326785 s** and displacement **93,750,000 m**, agreeing with the rounded quoted displacement. With R_bubble = 50 m, this is **1,875,000 bubble radii**, not **31,000**. The difference is a factor of about **60.48**.

**Status/confidence:** Terminology and scale discrepancy; high. Rounded runtime and displacement are not flagged as errors.

**Change:** Write “Ω = 2π rad/s (f = 1 Hz)” and replace the radius-count comparison using the stated 50 m radius, or specify a different radius explicitly.

### D15 — Telemetry is labeled one timestep before the state it records

**Location:** A.1 pp.26–28.

**Finding:** The loop labels t = nΔt, advances the position and field, then records them with that old t. The record labeled t = 0 is at actual state time Δt. The last record's state is at NtΔt, but its label is (Nt−1)Δt. This is why the quoted initial energy is consistent with the first updated value rather than the untouched initial field. The offset is small in absolute time but matters for exact reproduction and startup interpretation.

**Status/confidence:** Exact update-order discrepancy; high.

**Change:** Record the untouched initial state before the loop, and use (n+1)Δt after each update; alternatively record before updating throughout.

### D16 — Joule/watt and T00 units require conventions and calibration

**Location:** energy labels pp.12,27–29; `T_snap = eps_I / C**2` p.28.

**Finding:** Given dimensional spatial coordinates and c_I, assigning ε_I the units J/m³ requires [I_R]² = kg/m or an explicitly dimensioned conversion factor. The simulation paper does not establish that calibration from the informational coordinate to physical energy. If ε_I has energy-density units, ε_I/C² has mass-density units; whether that object should be called T00 depends on coordinate/index conventions that are not supplied by the plotting expression alone.

**Status/confidence:** Missing normalization/convention; high for dimensional bookkeeping. This is not a claim that no consistent choice could exist in an extended theory.

**Change:** State field units, the normalization/action that fixes the energy scale, and tensor coordinate/index conventions. Until then label numerical energies and rates as code units rather than independently established J and W.

## Proofs and nearby-case extensions delivered

There is **no named theorem or complete mathematical proof in this simulation paper** to transcribe directly into Lean. Its predecessor's claimed derivations are outside the audited document. Lean and Lake were unavailable in the environment, and no proof-assistant certification is claimed.

The notebook instead takes the requested nearby-case-extension route:

1. **Heterogeneous energy theorem.** For a smooth periodic solution of u_tt = div(a(x)∇u) − b(x)u_t − m(x)u − αN·∇u, with time-independent a ≥ a_min > 0, m ≥ 0, b ≥ b_min > 0 and bounded N, the proof gives
   
   E′ ≤ α²‖N‖∞² E/(b_min a_min),
   
   and its integrated exponential bound. It uses a symbolically checked local energy cancellation, periodic integration by parts, a checked Young-inequality square, and a stated differential-inequality integration. Zero shift gives nonincreasing energy. The theorem is a smooth-solution a priori bound, not an existence or uniqueness proof.
2. **Constant-shift modal theorem.** For β > 0, K > 0 and A = αNk_x, realification gives p(s) = (s² + βs + K)² + A². Its Hurwitz determinants reduce modal asymptotic stability to **A² < β²K**. SymPy verifies the polynomial determinants and neutral boundary, and numerical roots check both sides of the threshold. The proof does not extend this condition without further work to variable shifts or the fully discrete scheme.

## What passed without correction

- The restoring and damping signs in the printed equation match the appendix.
- Substituting negative N_x gives a positive coefficient multiplying u_x in the acceleration, with no missing minus sign.
- The front exponential is negative, as intended; text extraction alone can misleadingly obscure its minus sign.
- The ramp is continuous with zero endpoint slopes at 0 and T_r.
- The central stencils' formal second-order Taylor factors are 1/12 and 1/6 on a consistent smooth mesh.
- The chosen parameters satisfy the **zero-shift 3D** recurrence stability condition: K_max Δt² + 2βΔt ≈ **1.080009 < 4**. This is not a proof for the actual variable-shift run.
- The rounded reported runtime and displacement agree with the printed parameter choices.

The notebook establishes the algebra and counterexamples above. It neither disproves a more fully specified informational theory nor verifies physical warp transport.
