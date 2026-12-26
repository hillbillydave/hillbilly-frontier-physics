Refine Your Warp-Bubble Model tests a simplified 3D informational-field equation against an analytic Fourier solution, separating mesh and time errors. It also analyzes refinement sequences from your own solver.

## Methods

- **Reference case** — zero-shift limit of Blackwell & Beardsley (2026), [version DOI 10.5281/zenodo.20028584](https://doi.org/10.5281/zenodo.20028584), Appendix A. A periodic cube contains a centered periodized Gaussian with zero initial velocity, obeying Ï = cᵢ²ΔI − βᵢİ − (2π)²I. NumPy diagonalizes the seven-point finite-difference Laplacian.
- **Independent sweeps** — mesh refinement uses exact semidiscrete time evolution; time refinement fixes the finest mesh. Q = ⟨I(t),I(0)⟩/⟨I(0),I(0)⟩. Field L2 errors are normalized by the initial field norm.
- **Extrapolation** — last-three-level Richardson order, limiting Q, fine-level estimate, and GCI with safety factor 1.25. Non-monotonic, unresolved, or implausible-order sequences receive no extrapolation. GCI is not a confidence interval.

## Time integrators

| Method | Order | Implementation and stability |
|---|---:|---|
| Appendix A | 1 | Velocity-first Euler; Δt²ωmax² + 2βΔt < 4 |
| Verlet | 2 | Strang-split exact damping half-steps around velocity Verlet; Δt²ωmax² < 4 |
| Leapfrog | 2 | Centered displacement/damping recurrence, Taylor startup, synchronized centered velocity for energy; Δt²ωmax² < 4 |
| RK2 | 2 | **Implicit midpoint**, solved per Fourier mode; A-stable for this linear damped-wave case |

RK2 is not explicit midpoint or Heun: explicit second-order RK has no nonzero stable interval for undamped imaginary eigenvalues. A-stability does not imply accuracy at large steps. Verlet and leapfrog are equivalent for this linear undamped problem; they treat damping differently. Default-case temporal orders were approximately 2.000, 2.000, and 2.001 respectively. Stability checks use the coarsest time step and highest mesh frequency; invalid explicit steps are rejected, not adjusted.

## Parameters

| Parameter | Default | Meaning / supported range |
|---|---|---|
| Data source | Computed | Reference simulation or uploaded sequence |
| Integration | Appendix A | First-order baseline or any second-order method above; existing selection is retained |
| Meshes | 16³ → 32³ → 64³ | Alternative 8³ → 16³ → 32³ |
| Step counts | 64 → 128 → 256 | Coarse count 32, 64, or 128, then doubled twice |
| Final time | 1 μs | Fixed endpoint, 0.05–3 μs |
| Cube side | 300 m | Periodic domain, 100–1000 m |
| Gaussian σ | 30 m | 10–100 m; σ/coarse h ≥ 0.75 required |
| Amplitude | 10⁻⁷ | Positive peak field ≤1; affects energy but not normalized Q |
| Wave speed cᵢ/c | 0.30 | 0.01–0.50 |
| Damping βᵢ | 300 s⁻¹ | 0–10,000 s⁻¹ |
| Wave-speed scenario | ±1% | 0–20%; half-range of exact Q, not statistical uncertainty |

## Inputs and outputs

- **Uploaded sequences** — CSV `study,spacing,q`; optional `reference`. Supply 3–200 rows, ≥3 per study, positive spacings with constant refinement ratio within 1%, fixed physical endpoints, and consistent Q meaning/units. Imported convergence replaces the built-in ledger; reference diagnostics still compute separately.
- **Results** — field/difference slices, normalized energy, convergence plots, Richardson ledger, error budget, and JSON/CSV/Markdown downloads in the tool’s output directory. JSON and methods summary identify the selected integrator. The first display is a computed default snapshot; changed controls require rerunning. Last-run labels remain attached to their results.

## Assumptions and limits

- **Reduced model** — asymmetric shift/advection and prescribed 5c motion are omitted. This is not a full GR solution, reproduction of the paper’s 0.0625 s run, or physical propulsion validation. Model-form error is unquantified.
- **Source discrepancies** — Appendix A uses velocity-first Euler despite prose saying leapfrog, and centered advection despite prose saying upwind. The reference corrects duplicated periodic endpoints and replaces truncated off-center initial data.
- **Interpretation** — 2π rad/s is 1 Hz; β=300 s⁻¹ overdamps the uniform mode. Positive quadratic energy does not establish Einstein energy conditions. Published joule/watt values are not calibrated here. Space/time errors can cancel; input sensitivity is a scenario rather than measured uncertainty.
