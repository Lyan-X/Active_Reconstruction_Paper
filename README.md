# Risk-Aware Execution Budget Pacing for Active Gaussian Object Reconstruction

Course paper and experiment code by Yan Liu, Beijing University of Posts and Telecommunications. The study uses an ObjSplat-derived reconstruction loop to evaluate a causal motion-time admission gate. The upstream planner retains responsibility for view selection and route order.

## Contents

- `paper/` contains the seven-page PDF, editable LaTeX source, bibliography, vector figures and font licenses.
- `route1_budget_pacing/code/` contains the predictor, historical replay and unit tests.
- `risk_ablation/` contains repeated-run analysis, risk-weight sweeps, plotting and action diagnostics.
- `aris/tools/` contains the ARIS run-state and evidence precheck tools. The upstream MIT license is in `aris/LICENSE`.
- Raw run ledgers, scene provenance, simulator scripts and ARIS records are kept locally. `local_evidence/` and `experiments/evidence/` are excluded from Git.

The original ObjSplat implementation is at https://github.com/Li-Yuetao/ObjSplat. The project-specific Isaac Sim integration and assets are maintained in the lab environment. The included scripts document the experiment and support analysis of the exported records. Full simulation requires that integration and a configured GPU environment.

## Build the paper

From `paper/`, run `latexmk -pdf main.tex` with a TeX installation and BibTeX. The included CVPR style files and font licenses accompany the source. The PDF was also compiled from an extracted source archive using Tectonic.

## Run tests and analysis

From the repository root, run `python -B -m unittest discover -s route1_budget_pacing/code`.

For local evidence, use the following commands. The historical replay reads the local `experiments/evidence/` directory. Install NumPy, Matplotlib and Pillow for figure generation.

```text
python -B risk_ablation/analyze_repeats.py --evidence local_evidence/evidence_export --output local_evidence/analysis --calibration local_evidence/frozen_calibration.json
python -B risk_ablation/risk_sweep.py --project-root . --output local_evidence/analysis/sweep
python -B risk_ablation/finalize_analysis.py --evidence local_evidence/evidence_export --output local_evidence/analysis/action_diagnostics.json
```

Plotting scripts write to their supplied output paths. Use a copy of `paper/` when regenerating figures and tables.

## Study scope

The online study contains 54 serial runs, two objects, three motion caps, three gates and three timing repeats. The risk margin changed five of 321 admission decisions. All gates had zero observed online motion-cap overruns. The margin is heuristic and does not guarantee a hard cap. Motion time excludes sensing, planning and mapping. The results do not establish a general reconstruction-quality advantage.

ARIS recorded workflow state and checked selected numerical claims. The saved state has no independent acceptance verdict. The earliest simulation identifiers precede this run-state record.

## Sharing

Raw run records, historical traces and simulator scripts are excluded from this repository because they contain lab paths and private evidence. The analysis requires those local inputs. The included ARIS tools are distributed under their upstream MIT license. CVPR style and font notices are retained under `paper/`.
