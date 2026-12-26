# Reproduce the capacity–expansion comparison

This is an offline forward-simulation package, not a new fit to observed galaxies.
It compares identical Plummer baryonic inputs using five operational accounts and
separates the April paper's printed potential from the different linked v3.3 code.
Read `model_specifications.md` and `comparison_report.md` before interpreting results.

## Run

From this extracted directory:

```bash
python3 run_simulations.py --output results
```

NumPy, SciPy, pandas, and Matplotlib must already be available in your Python
environment. `requirements.txt` lists dependencies; the exact execution versions
are recorded in `results/validation.json`. No network requests or fitting runs are
made by the script. The seed is fixed at 20261117.

The process overwrites files in the output directory you select. Inputs are read
relative to the script location, so it can also be invoked from another directory.

## What is included

- `run_simulations.py`: all model functions, calibrations, simulations, sensitivity
  scans, prediction contrasts, figure generation, and automated numerical checks.
- `inputs/author_v3_3.py`: unmodified source snapshot by David E. Blackwell, used
  only to check that our halo implementation matches his function. Its `main`
  fitting routine is not run. The repository README describes the code as MIT;
  no separate LICENSE file was present in the inspected tree.
- `inputs/author_joint_fit_log.txt`: author's posted rounded fit log; its joint
  vector is transcribed explicitly in the script and model specifications.
- `inputs/mw_rotation_data.csv`, `inputs/draco_rotation_data.csv`: the author's
  repository input tables, used only for the separate source-objective audit.
  Their observational provenance has not been independently established.
- `provenance.json`: version DOI, original PDF checksum, pinned GitHub commit,
  source URLs, local snapshot paths, and SHA-256 hashes.
- `results/rotation_curves.csv`: 8,000 rows, with system, model, radius [kpc],
  signed acceleration [(km/s)^2/kpc], signed circular speed squared [(km/s)^2],
  speed [km/s], and circular-orbit validity flag. Empty speed cells mean negative
  speed squared, not a zero value.
- `results/dispersion_curves.csv`: 300 rows, projected radius [kpc], model,
  line-of-sight dispersion [km/s], and domain-status flag. Printed-law dispersions
  are explicitly not evaluated where the selected inward-force criterion fails.
- `results/discriminating_predictions.csv`: 27 fixed-parameter contrasts, their
  gaps and illustrative uncertainty budgets. These are not observed significances.
- `results/sensitivity.csv`: 640 draws across the declared restricted paper-law,
  NFW scale-radius and MOND acceleration-scale experiments. The scan is not a
  posterior and does not reproduce the paper's full 14-parameter stress test.
- `results/validation.json`: exact parameters, numerical check results, source-fit
  reconstruction, warnings, and execution versions.
- `results/comparison.png`: synthetic rotation curves, signed force diagnostic,
  isolated isotropic dwarf dispersions, and selected outer-ratio scan envelopes.

## Limits

No realistic Milky Way disk geometry, external-field MOND, stellar anisotropy,
measurement-noise realizations, or empirical model selection is performed. The
spatial metric, observer-channel calibration, and cross-domain transport or
scattering laws are not supplied by the target paper, so numerical predictions for
lensing, pulsar clocks, superconducting temperatures, and UPC cross sections are
not invented here.
