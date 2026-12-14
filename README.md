# PSA Field Lift

Paper companion for **Clearance-Affine Anticipation for Dynamic Navigation: Forecast Guarantees and Planning Tradeoffs**, by Satyaki Maitra and Pawel Orzechowski. The manuscript is under review at *Frontiers in Robotics and AI*.

The paper studies a bounded logistic clearance field forecast by a shear in log-odds coordinates and queried by a planner at nominal arrival times. An exact point-to-set tangent under the theorem’s motion assumptions gives a conditional upper field bound. The matched and controlled navigation results are benchmark-specific, with favorable and adverse effects.

- [December revision archive and checksums](https://github.com/Gubgubi/PSA-Field-Lift/releases/tag/frontiers-revision-v1.0) includes software, protocols, trial and attempt records, compact paths, pilot observations, frozen routes, and analysis and figure material.
- [Evidence inventory and replay instructions](revision/README.md) identify the inputs, results and scripts for the experiments and supplement.
- [October companion](companion/README.md) preserves the original 19 files and their [provenance](PROVENANCE.json).

The [mathematical notebook](companion/notebooks/00_psa_field_lift_math.ipynb), [MockSimDyn workflow](companion/notebooks/01_psa_field_lift_mocksimdyn.ipynb), [maintained cross-planner notebook](companion/notebooks/03_psa_cross_planner_mocksimdyn.ipynb) and [frozen historical execution](companion/notebooks/executed-03-result65.ipynb) remain available. The maintained notebook differs from the historical execution. The optional AirSim notebook is explanatory.

The archived analyses can be replayed from saved data. The archive does not reconstruct the complete original software image, every historical query, or exact reruns of historical episodes. Historical, theory-matched, and observation-derived estimators retain separate records and controls.

Use [CITATION.cff](CITATION.cff) for attribution and [LICENSE.md](LICENSE.md) for the MIT software and CC BY 4.0 data and documentation terms.
