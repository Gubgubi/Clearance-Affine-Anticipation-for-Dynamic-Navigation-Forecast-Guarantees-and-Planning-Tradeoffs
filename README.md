# PSA Field Lift

Companion for **Clearance-Affine Anticipation for Dynamic Navigation: Forecast Guarantees and Planning Tradeoffs**, by Satyaki Maitra and Pawel Orzechowski. The paper is under review at *Frontiers in Robotics and AI*.

The paper studies a bounded logistic clearance field forecast by a shear in log-odds coordinates and queried by a planner at nominal arrival times. The conditional field guarantee and the benchmark navigation outcomes address separate questions.

**October records.** The October companion files and READMEs preserve the original selection. Statements about omitted or on-request materials describe that selection. The current paper release adds the raw trial and attempt records, compact paths, controlled-study inputs, and figure-generation materials listed in the [reproduction guide](companion/REPRODUCE.md).

| Material | Where to find it |
| --- | --- |
| Mathematical and simulation notebooks | [Notebooks](companion/notebooks/) includes the mathematical formulation, MockSimDyn examples, maintained notebook 03 and the frozen Result65 execution. The optional AirSim notebook is explanatory. |
| Trial data, analysis, experiment code, and figures | Download the [paper archive](https://github.com/Gubgubi/Clearance-Affine-Anticipation-for-Dynamic-Navigation-Forecast-Guarantees-and-Planning-Tradeoffs/releases/tag/paper). The [evidence inventory and replay instructions](companion/REPRODUCE.md) identify the relevant files and reproduction limits. The [historical study tables](companion/results/large-study/) also remain browsable in the repository. |
| Provenance and checksums | [Archive provenance](companion/ARCHIVE_PROVENANCE.json), [checksums](companion/SHA256SUMS.txt), and the [original companion manifest](companion/manifest.json). |

The archive includes the historical, theory-matched and observation-derived studies with their separate estimators, records and controls. The frozen Result65 notebook and manifest identify the historical execution. The maintained notebook 03 contains a later configuration. The verified replay recomputes analyses from saved data.

Use [CITATION.cff](CITATION.cff) for attribution. [LICENSE.md](LICENSE.md) explains the MIT and CC BY 4.0 file-level terms and third-party notices. [AI assistance](AI_ASSISTANCE.md) records the current disclosure.
