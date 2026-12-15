# Paper evidence inventory

Download the ZIP, checksum, and complete member manifest from the [versioned release](https://github.com/Gubgubi/Clearance-Affine-Anticipation-for-Dynamic-Navigation-Forecast-Guarantees-and-Planning-Tradeoffs/releases/tag/paper).

**October records.** The October companion files and READMEs preserve the original selection. Statements about omitted or on-request materials describe that selection. The current paper release adds the raw trial and attempt records, compact paths, controlled-study inputs, and figure-generation materials listed in the reproduction guide. The table below gives paths from the root of the extracted ZIP.

| Evidence | Paths inside the archive |
| --- | --- |
| Mathematics, MockSimDyn, and estimators | `papers/psa-field-lift/notebooks/`, the executed notebook in `papers/psa-field-lift/supplementary/large-study/notebooks/`, and `papers/psa-field-lift/revision/frontiers-round-1/experiments/` cover mathematical formulation, simulator, historical, matched and observation-derived fields, planners, and direct A*. The parallel `papers/psa-field-lift/revision/frontiers-round-1/sipp/` directory contains the time-aware baseline. |
| Historical study | `papers/psa-field-lift/supplementary/large-study/data/` contains 3,200 trial summaries, 2,800 paired comparisons, compact paths, and frozen identities. `raw/result65/checkpoint/` holds all original results and attempts. |
| Matched results and Figure 5 | `revision-results/matched-study/`, `revision-results/analysis/matched-summary.json`, `revision-results/analysis/Figure05.pdf`, and `papers/psa-field-lift/revision/frontiers-round-1/statistics/results/paired-effects.csv` document matched and direct experiments and paired inference. |
| Controlled studies and Table 7 | `papers/psa-field-lift/supplementary/controlled-pilot/`, `revision-results/controlled-o/`, `revision-results/controlled-sipp/`, and the controlled summaries in `revision-results/analysis/` preserve the distinct six- and 60-world evidence. |
| Bound and interpolation audits | `papers/psa-field-lift/revision/frontiers-round-1/mathematics/` and `papers/psa-field-lift/revision/frontiers-round-1/diagnostics/`, `papers/psa-field-lift/supplementary/frozen-decisions/`, and `revision-results/analysis/` document the bounds, fixed routes, and nominal and zero-horizon checks. |
| RRT* sensitivity | `revision-results/rrt-fixed/`, `revision-results/rrt-closed-loop/`, `revision-results/rrt-retained/`, and `revision-results/analysis/rrt-retained-3000-disposition.json` provide records and assignments. The 16 runs at the unfinished 3,000-proposal retention setting are archival. |
| Figures and October supporting selection | `papers/psa-field-lift/figures/`, `papers/psa-field-lift/supplementary/illustrative-snapshots/`, and `prior-author-selection/` hold figure inputs, saved illustrative routes, and the frozen October selection. `article-figures/` holds the final figure PDFs. |

## December Figure 5

The final Figure 5 combines the historical and theory-matched gain responses. The saved figure is `revision-results/analysis/Figure05.pdf`. Its generator is `papers/psa-field-lift/revision/frontiers-round-1/publication/figure05.py`. The gain-response figure in the October materials is the earlier historical-only version.

## Verify and replay saved analyses

Extract the release ZIP and activate a fresh Python 3.14 environment. Run the following commands from the extracted archive root. Use all three dependency files. The third installs PyMuPDF for `prior-author-selection/code/make_bottleneck_label.py`. These saved-analysis dependencies are separate from the historical notebook environment.

```sh
python -m pip install -r papers/psa-field-lift/supplementary/large-study/requirements-analysis.txt
python -m pip install -r papers/psa-field-lift/revision/frontiers-round-1/archive/requirements-round1.txt
python -m pip install -r prior-author-selection/code/requirements-figures.txt
python -m pip check
python papers/psa-field-lift/revision/frontiers-round-1/archive/stage_archive.py verify /path/to/PSA-Field-Lift-Paper-Archive.zip
```

Use `SHA256SUMS.txt` from the release to check the ZIP and manifest. The `verify` command strictly checks the original payloads against the embedded manifest. Those SHA-256 checks apply on every supported platform.

Byte-identical saved-analysis replay was verified on Windows with Python 3.14, the dependencies above, and one OpenBLAS and OpenMP thread. Use a short, writable receipt path on Windows. Set `OPENBLAS_NUM_THREADS` and `OMP_NUM_THREADS` to `1` before running the strict replay command. On Linux, run `export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. In PowerShell, set them with `$env:OPENBLAS_NUM_THREADS='1'` and `$env:OMP_NUM_THREADS='1'`.

```sh
python papers/psa-field-lift/revision/frontiers-round-1/archive/stage_archive.py replay /path/to/PSA-Field-Lift-Paper-Archive.zip --receipt /short/path/replay.json
```

The strict replay compares regenerated outputs byte for byte. Environments can differ in line endings, floating-point serialization, and PDF metadata or compression. In the prior Linux audit, saved-data scripts completed after installing PyMuPDF. The 64-route CSV matched in structure, identifiers, order, and nonnumeric fields, with 13 numeric differences and a maximum absolute difference of about 3.6 × 10⁻¹⁵. Some JSON files had identical parsed values with different line endings. The regenerated Figure 5 had identical rendered pixels and different PDF bytes. The all-in-one strict replay can reject outputs that are numerically or visually equivalent.

Run this command to regenerate the December Figure 5 after installing the dependencies.

```sh
python papers/psa-field-lift/revision/frontiers-round-1/publication/figure05.py --history papers/psa-field-lift/supplementary/large-study/data/trials.csv --manifest papers/psa-field-lift/revision/frontiers-round-1/experiments/MATCHED_MANIFEST.json --matched revision-results/matched-study --output Figure05-replayed.pdf
```

The full original historical query log and runtime image are unavailable. The archive contains no physical robot measurements. Saved-data replay covers the recorded analyses and figures, with complete historical episode execution outside its scope. [License scope](../LICENSE.md) · [Release provenance](ARCHIVE_PROVENANCE.json)
