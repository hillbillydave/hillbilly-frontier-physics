# Warp-bubble refinement study

Source: Blackwell & Beardsley (2026), DOI 10.5281/zenodo.20028584, Appendix A.

This is a zero-shift periodic damped-wave verification case, not a reproduction of the published long run, a GR solution, or physical validation.

Q = initial-field projection <I(t),I(0)> / <I(0),I(0)>. All tabulated Q errors are absolute dimensionless differences. Field L2 errors are normalized by initial field norm. Imported Q may use any consistent units; its meaning is supplied by the user.

## grid

p=2.1086809553276855; extrapolated Q=-0.3694154830150179; fine estimate=0.0013109145013010083; GCI (%)=0.4420087529791103. Monotonic sequence; check asymptotic range.

## time

p=1.0399487244438235; extrapolated Q=-0.3706770261446649; fine estimate=0.0013546143934339465; GCI (%)=0.45847962049294433. Monotonic sequence; check asymptotic range.

## Settings

```json
{
  "useDemoData": true,
  "domain": 300,
  "sigma": 30,
  "amplitude": 1e-07,
  "speed": 0.3,
  "beta": 300,
  "duration": 1,
  "grid": 16,
  "steps": 64,
  "uncertainty": 1,
  "scheme": "appendix"
}
```

## Limits

Appendix uses velocity-first Euler, not the claimed leapfrog; its advection gradient is centered, not the claimed upwind scheme. Periodic coordinates here exclude the duplicated endpoint. Initial data are a centered periodized Gaussian (not the truncated off-center published initial condition). The advection/shift coupling and prescribed 5c trajectory are excluded from the field solver. Energy uses the positive semidiscrete quadratic functional and has no independently calibrated SI energy scale. beta=300 s^-1 is overdamped for the uniform omega=2pi rad/s mode; 2pi rad/s = 1 Hz. Published energy/power values are not used as calibration. Richardson uses the last three levels and is withheld for non-monotonic or unresolved sequences. GCI uses safety factor 1.25, not a confidence interval.
