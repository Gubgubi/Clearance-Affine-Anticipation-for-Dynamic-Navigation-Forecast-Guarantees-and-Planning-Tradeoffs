# Paper evidence inventory

Download the ZIP, checksum, and complete member manifest from the [versioned release](https://github.com/Gubgubi/Clearance-Affine-Anticipation-for-Dynamic-Navigation-Forecast-Guarantees-and-Planning-Tradeoffs/releases/tag/paper).

| Evidence | Paths inside the archive |
| --- | --- |
| Mathematics, MockSimDyn, and estimators | `papers/psa-field-lift/notebooks/`, the executed notebook in `papers/psa-field-lift/supplementary/large-study/notebooks/`, and `papers/psa-field-lift/revision/frontiers-round-1/experiments/` cover mathematical formulation, simulator, historical, matched and observation-derived fields, planners, and direct A*. The parallel `sipp/` directory contains the time-aware baseline. |
| Historical study | `papers/psa-field-lift/supplementary/large-study/data/` contains 3,200 trial summaries, 2,800 paired comparisons, compact paths, and frozen identities. `raw/result65/checkpoint/` holds all original results and attempts. |
| Matched results and Figure 5 | `revision-results/matched-study/`, `revision-results/analysis/matched-summary.json`, `revision-results/analysis/Figure05.pdf`, and the revision `statistics/` directory document matched and direct experiments and paired inference. |
| Controlled studies and Table 7 | `papers/psa-field-lift/supplementary/controlled-pilot/`, `revision-results/controlled-o/`, `revision-results/controlled-sipp/`, and the controlled summaries in `revision-results/analysis/` preserve the distinct six- and 60-world evidence. |
| Bound and interpolation audits | The revision `mathematics/` and `diagnostics/` directories, `papers/psa-field-lift/supplementary/frozen-decisions/`, and `revision-results/analysis/` document the bounds, fixed routes, and nominal and zero-horizon checks. |
| RRT* sensitivity | `revision-results/rrt-fixed/`, `revision-results/rrt-closed-loop/`, `revision-results/rrt-retained/`, and `revision-results/analysis/rrt-retained-3000-disposition.json` provide records and assignments. The 16 runs at the unfinished 3,000-proposal retention setting are archival. |
| Figures and October supporting selection | `papers/psa-field-lift/figures/`, `papers/psa-field-lift/supplementary/illustrative-snapshots/`, and `prior-author-selection/` hold figure inputs, saved illustrative routes, and the frozen October selection. |

## Verify and replay saved analyses

Extract the ZIP, prepare Python 3.14, and run these commands from its root. On Windows, use a short path for the replay receipt.

```sh
python -m pip install -r papers/psa-field-lift/supplementary/large-study/requirements-analysis.txt
python -m pip install -r papers/psa-field-lift/revision/frontiers-round-1/archive/requirements-round1.txt
python papers/psa-field-lift/revision/frontiers-round-1/archive/stage_archive.py verify /path/to/PSA-Field-Lift-Paper-Archive.zip
python papers/psa-field-lift/revision/frontiers-round-1/archive/stage_archive.py replay /path/to/PSA-Field-Lift-Paper-Archive.zip --receipt /short/path/replay.json
```

Replay checks saved analyses and reference outputs. Historical software images, exhaustive logged queries, and exact historical episode reruns are outside its scope. See [license scope](../LICENSE.md) and [release provenance](ARCHIVE_PROVENANCE.json).
