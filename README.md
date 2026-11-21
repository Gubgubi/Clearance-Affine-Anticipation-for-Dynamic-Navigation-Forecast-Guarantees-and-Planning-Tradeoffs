# PSA Field Lift

Paper companion for **PSA as a General Phase-Space Lift of Temporally Evolving Navigation Fields**.

PSA combines a navigation field with its local temporal trend to forecast moving-obstacle danger. This repository contains the paper notebooks and saved study summaries, with ongoing follow-up research excluded.

## Explore the code

| Notebook | Contents |
| --- | --- |
| [00: Mathematical formulation](companion/notebooks/00_psa_field_lift_math.ipynb) | Core field lift and consistency checks; no simulator required |
| [01: A* in MockSimDyn](companion/notebooks/01_psa_field_lift_mocksimdyn.ipynb) | Explanatory dynamic-obstacle planning workflow |
| [02: Optional AirSim integration](companion/notebooks/02_psa_field_lift_airsim.ipynb) | Unexecuted workflow requiring an external simulator |
| [03: Cross-planner study](companion/notebooks/03_psa_cross_planner_mocksimdyn.ipynb) | Maintained study notebook with embedded runtime modules |
| [Historical execution](companion/notebooks/executed-03-result65.ipynb) | Frozen historical execution with saved outputs; distinct from maintained 03 |

Start with notebook 00. GitHub can display notebook source and saved outputs without installation. Languages/tools: Python, NumPy, SciPy, pandas, Matplotlib and Jupyter. PyTorch is not a dependency of this companion.

## Local use

The original companion records Python 3.11 and exact package pins. Installation has not been revalidated for this packaging.

```sh
python -m venv .venv
# Activate the environment using your operating system's command.
python -m pip install -r companion/code/requirements-notebooks.txt
# Open a notebook in a Jupyter-compatible editor, such as VS Code.
```

The notebooks embed their implementation. Read each notebook's execution controls before enabling experiments. AirSim additionally requires the optional requirements file and an external simulator; no simulator binary is supplied.

Check historical source identities without running an experiment:

```sh
python companion/code/verify_source_identities.py
```

## Saved results and limitations

The [saved study](companion/results/large-study/) contains 3,200 trial records and 2,800 paired comparisons: 204 improved, 347 worsened and 2,249 unchanged reach outcomes against matched reactive controls. These mixed results do not establish a general navigation benefit or safety guarantee. The conditional field theorem does not establish route safety or preserve route-cost ordering.

This selection does not supply all historical queries, exact episode replay, every pilot input or all figure-regeneration materials. Read the [original companion README](companion/README.md) for the detailed scope and on-request supporting-data description. No experiment was run for this packaging.

## Attribution and provenance

Research and contributor attribution remain as recorded in the paper and original notebooks. The existing manuscript [AI-assistance disclosure](AI_ASSISTANCE.md) is retained. Packaging does not establish percentages of human or AI authorship or replace contributor attestations.

All 19 files under `companion/` are byte-for-byte copies of the selected Frontiers paper companion dated 24 October 2026. [PROVENANCE.json](PROVENANCE.json) records the archive hash. The original manifest is retained unchanged. This repository uses fresh history, with no private development commits.

No new license is granted by this packaging. Public visibility alone is not an open-source license. Third-party dependencies retain their own terms.
