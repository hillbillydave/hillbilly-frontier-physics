# Warp-bubble refinement study

Source: Blackwell & Beardsley (2026), DOI 10.5281/zenodo.20028584, Appendix A.

This is a zero-shift periodic damped-wave verification case, not a reproduction of the published long run, a GR solution, or physical validation.

Q = initial-field projection <I(t),I(0)> / <I(0),I(0)>. All tabulated Q errors are absolute dimensionless differences. Field L2 errors are normalized by initial field norm. Imported Q may use any consistent units; its meaning is supplied by the user.

## grid

p=3.0691779362794973; extrapolated Q=-0.32573112007188215; fine estimate=3.101915960901945e-05; GCI (%)=0.011904801196766599. Monotonic sequence; check asymptotic range.

## time

p=0.9999341096310138; extrapolated Q=-0.3256996956233463; fine estimate=0.0017225253652000685; GCI (%)=0.6576086070149179. Monotonic sequence; check asymptotic range.

## Time integration

Appendix A · velocity-first Euler. Expected order: 1. Explicit velocity damping followed by field drift; first-order baseline.

The stability utilization applies to the coarsest time step and the highest supported mesh frequency. RK2 uses implicit midpoint, not explicit midpoint/Heun: explicit RK2 has no nonzero stable interval for undamped imaginary eigenvalues.

## Settings

```json
{
  "beta": 300,
  "grid": 16,
  "sigma": 30,
  "speed": 0.19,
  "steps": 64,
  "domain": 300,
  "scheme": "appendix",
  "duration": 1,
  "amplitude": 1e-07,
  "uncertainty": 0.5,
  "useDemoData": true,
  "dirName": "refineYourWarpBubbleModel",
  "outdir": "apps/refineYourWarpBubbleModel/output"
}
```

## Limits

Appendix uses velocity-first Euler, not the claimed leapfrog; its advection gradient is centered, not the claimed upwind scheme. Periodic coordinates here exclude the duplicated endpoint. Initial data are a centered periodized Gaussian (not the truncated off-center published initial condition). The advection/shift coupling and prescribed 5c trajectory are excluded from the field solver. Energy uses the positive semidiscrete quadratic functional and has no independently calibrated SI energy scale. beta=300 s^-1 is overdamped for the uniform omega=2pi rad/s mode; 2pi rad/s = 1 Hz. Published energy/power values are not used as calibration. Richardson uses the last three levels and is withheld for non-monotonic or unresolved sequences. GCI uses safety factor 1.25, not a confidence interval.
