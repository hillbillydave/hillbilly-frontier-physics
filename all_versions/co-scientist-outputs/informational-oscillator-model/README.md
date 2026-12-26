# Reproduce the informational-coordinate scenario study

This is an oscillator scenario model, NOT a propulsion or relativistic field solver.
Read report.md for equations, assumptions, source audit, and interpretation.

Run with Python and numpy, scipy, pandas, matplotlib available:

    python3 model.py

Outputs are saved beside model.py. No network access is needed. The script
recreates parameters.csv, scenario_metrics.csv, time_series.csv,
design_and_checks.json, and all three figures. report.md is the accompanying
interpretive report and is not automatically regenerated when parameters change.

Source: https://doi.org/10.5281/zenodo.19864167
Source PDF MD5: 5c19cbc616c308dad28d23c8cc48bca1
Zenodo record file size: 572486 bytes. The PDF is not redistributed here.

Observed environment:
{
  "python": "3.14.4",
  "numpy": "2.5.4",
  "scipy": "1.18.1",
  "pandas": "3.1.1",
  "matplotlib": "3.11.2"
}

Design requirements: steady amplitudes .01 and .005 coordinate units ±5%,
quadrature phase ±5 degrees, and separate start-up transient <2% at 20 s.
The chosen design meets the phase requirement for identical transfer functions,
including common frequency drift; it does NOT guarantee phase under independent
drift. All controls, loss, uncertainty, and nonlinear coefficients are assumed.
Generalized forcing is not convertible to newtons or watts from this paper.

Ten scenarios; 8001 samples per scenario. CSV time units are seconds and
coordinate units are unresolved. Full precision selected design is in JSON.
