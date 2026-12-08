# Oscar Piastri lap-time forecasting with QR least squares

A MATH 420 project by **Hakim Nizam**, Washington State University. This study connects orthogonal projection, matrix factorizations and least squares to Formula 1 timing data across São Paulo, Las Vegas, Qatar and Abu Dhabi.

[Read the 10-page report](report/MATH420_Final_Report.pdf) · [Open the executed notebook](notebooks/MATH420_Piastri_Final_Project.ipynb) · [Browse the graphs](figures/) · [Sources and attribution](SOURCES.md)

**Question:** Do race-progression and tyre features predict specified Oscar Piastri lap durations more accurately than a training-mean benchmark?

The answer is mixed. A better fit to training data did not consistently produce better predictions. The analysis retains unsuccessful comparisons, inapplicable scenarios and unresolved eligibility instead of selecting only favourable results. A separate Abu Dhabi experiment predicts the published race-result order; its errors are measured in positions and kept separate from lap-time errors in seconds.

## Start here

- **Report:** the research question, data rules, proofs, worked predictions, results and limitations.
- **Notebook:** the computations and 17 saved graphs. Its embedded data make the notebook self-contained; no F1 account, API token, live stream or FastF1 download is needed to rerun it.
- **Data and results:** readable evidence summaries, historical inputs, saved predictions and derived outputs.

The final analysis was executed in a fresh kernel: **44 code cells, 17 inline graphs and zero error outputs**. The final evidence review is dated December 8, 2026. Rerunning the analysis reproduces completed experiments; it does not create a new pre-race prediction.

## Results at a glance

| Case | Experiment and outcome |
| --- | --- |
| **São Paulo** | Retrospective: train on 2026 laps 2–11 and test laps 12–14. Mean MAE **0.308 s**; QR-line MAE **1.425 s**, with three accepted targets. The original live first-stint pilot issued no forecast. |
| **Las Vegas** | Historical 2023-to-2024 test on laps 5–7: compound-mean MAE **3.276 s**; QR MAE **1.813 s**. The separately saved 2026 fresh Medium/Hard scenarios mismatched the actual Soft targets: **zero accepted targets; errors undefined**. |
| **Qatar** | The primary forecast was saved before FP1. Target durations were later confirmed, but the original precise timing-boundary and complete-archive requirements were not met. The experiment is **closed unverified/unscorable**: accepted count unknown; formal errors unavailable. Descriptive differences are labelled separately. |
| **Abu Dhabi** | Historical lap validation favoured QR, but the 2026 fresh Medium/Hard scenarios mismatched a used Soft start: **zero accepted targets; errors undefined**. The separate 22-driver order forecast had MAE **2.727 positions**, versus **2.636** for qualifying/grid order. |

An accepted count of zero is a known applicability failure. An unknown accepted count is an evidence limitation. Neither means zero prediction error. The 22 Abu Dhabi table rows belong to one race, not 22 independent race experiments; published NC tail rows are scored as table ordinals, not classified finishes.

## Example figures

### Training fit versus unseen laps

The São Paulo line fits its training observations more closely, but the mean is more accurate on the fixed three-lap test window.

![São Paulo retrospective training fit and held-out errors](figures/02_brazil_fit_and_heldout_errors.png)

### The separately issued Abu Dhabi order forecast

The frozen forecast and baseline use the same final published table. The all-driver comparison slightly favours the baseline.

![Abu Dhabi final race-order errors for the frozen QR forecast and grid baseline](figures/11_abu_final_position_errors.png)

### All 58 official Abu Dhabi lap durations

This descriptive graph includes pit involvement and deleted laps. It does not treat every plotted point as an eligible model target. Laps 5–7 remain fixed, and the Medium/Hard scenarios are inapplicable to those Soft laps.

![All 58 published Piastri Abu Dhabi elapsed lap durations, with pit and deletion annotations](figures/12_abu_complete_official_race.png)

## The mathematics

For a feature matrix $X$ and observed durations $y$, the fitted coefficients minimize $\lVert y-X\beta\rVert_2^2$. With independent columns, reduced QR gives $X=QR$, $Q^TQ=I$ and an invertible upper-triangular $R$. The implementation solves

$$R\widehat\beta=Q^Ty.$$

The report proves the orthogonal residual decomposition, uniqueness, and the projection formula $X\widehat\beta=QQ^Ty$. It also proves that the sample mean minimizes the constant-model objective, and explains why adding features cannot increase minimized **training** squared error. That statement supplies no guarantee about unseen laps. QR is the solver for the feature model; the mean benchmarks are least-squares models too. SVD supplies rank and conditioning diagnostics.

Raw durations from different circuits are not a shared measure of driver performance. Serial dependence, traffic, fuel, weather, tyre strategy and the small number of events limit the conclusions. No causal effect of watching a broadcast or calibrated uncertainty interval is claimed.

## Reproduce the analysis

Use **Python 3.14** to match the recorded environment. The dependency versions are in [requirements.txt](requirements.txt). A fresh Windows environment installed these dependencies and reproduced all 44 cells and 17 graphs on December 8, 2026. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/verify_repository.py
.\.venv\Scripts\python.exe scripts/run_notebook.py
```

On macOS or Linux, use `python3 -m venv .venv` and replace `.\.venv\Scripts\python.exe` with `.venv/bin/python` in the remaining commands. Last digits of numerical results can vary with numerical libraries and machines.

To work interactively, open the notebook in VS Code with its Python and Jupyter extensions and select the prepared environment. Alternatively, install and start JupyterLab:

```powershell
.\.venv\Scripts\python.exe -m pip install jupyterlab
.\.venv\Scripts\python.exe -m jupyterlab
```

Run All writes derived exports under `math420_notebook_outputs/` in the notebook's working directory. The repository includes the saved outputs for readers who only want to inspect the work.

## Repository guide

| Location | Contents |
| --- | --- |
| [report/](report/) | Compiled PDF, editable LaTeX and the report's figure assets. |
| [notebooks/](notebooks/) | The self-contained final notebook, with executed outputs. |
| [figures/](figures/) | All 17 notebook graph previews, including the `abu_pre_race/` subfolder. |
| [data/](data/) | Public evidence copies, current case summaries and saved prediction records. |
| [results/](results/) | Derived summaries and comparison tables. |
| [scripts/](scripts/) | Repository verification and notebook execution entry points. |
| [validation/](validation/) | Recorded checks for the public repository. |

To edit the report, keep its `figures/` directory beside the LaTeX source. From `report/`, compile twice with `pdflatex -interaction=nonstopmode -halt-on-error MATH420_Final_Report.tex`, then inspect the rebuilt PDF and page count. The delivered report has 10 pages.

## Provenance and assistance

[SOURCES.md](SOURCES.md) distinguishes measurement sources, software APIs, mathematical references and related work. [AI_USE_RECORD.txt](AI_USE_RECORD.txt) describes AI assistance with the custom code, verification, figures and writing.

The public JSON files are sanitized, portable derivatives. The original frozen prediction archives remain unchanged in the author's local submission package. Original-source hashes and hashes of the public copies have different roles; a hash checks byte consistency, not independent authenticity or issue time. No full textbook or third-party source PDF/HTML archive is redistributed here. This is an independent student project with no university, Formula 1 or team endorsement.
