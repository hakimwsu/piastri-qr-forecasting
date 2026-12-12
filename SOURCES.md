# Sources and attribution

The [report](report/MATH420_Final_Report.pdf) contains the formal bibliography. The notebook includes a searchable code-reference map. This guide explains what each type of reference contributes.

## Mathematics and course background

- **Panayiotis J. Psarrakos and Michael J. Tsatsomeros, _Linear Algebra and Matrix Methods_, first edition, Cognella.** Sections 7.2–7.3, 8.4 and 8.5 connect orthogonal projection, QR least squares and SVD to the project. Targeted locations were checked in the student's Bookshelf copy; the book is not included in this repository.
- **Seong Jun Park, MATH 420 lecture notes, Washington State University, Fall 2026.** Lecture 23 and Lectures 27–29 supply course connections. The project report proves the projection/QR and mean-benchmark claims it uses; the course notes are not redistributed.
- **[MATH 300 decomposition notebook](https://github.com/say-yas/wsu_math300/blob/ef5f38f850dabb9a1f19068884ba4b0fa7bb2a5b/Nov6_decompositions/decompositions.ipynb), commit `ef5f38f`.** Background for computational decompositions and numerical tooling. It is not the verbatim source of this project's custom forecast rules.

- **E. Anderson et al., _LAPACK Users' Guide_, third edition, SIAM, 1999.** The official [QR factorization section](https://netlib.org/lapack/lug/node40.html) and [linear least-squares overview](https://netlib.org/lapack/lug/node27.html) support full-column-rank QR least squares, uniqueness and the triangular solve. This is a mathematical-method reference, not the origin of the custom forecasting code.

## Measurements, classifications and tyre evidence

**FIA timing and classification documents** support the numbered lap durations and published race tables. **Formula1.com results** cross-check the Abu Dhabi order and grid. **Pirelli reports** establish the starting-tyre and stop-sequence facts used to decide whether a saved scenario applies. Source URLs and selected observations are retained in the public evidence records.

| Event | Primary references used |
| --- | --- |
| São Paulo 2026 | FIA [Race Lap Analysis](https://www.fia.com/sites/default/files/2026_20_bra_f1_r0_timing_racelapanalysis_v01.pdf), [Race History Chart](https://www.fia.com/sites/default/files/2026_20_bra_f1_r0_timing_racehistorychart_v01.pdf) and [Race Deleted Lap Times](https://www.fia.com/system/files/decision-document/2026_sao_paulo_grand_prix_-_infringement_-_race_deleted_lap_times.pdf). |
| Las Vegas 2026 | FIA [Race Lap Analysis](https://www.fia.com/sites/default/files/2026_21_usa_f1_r0_timing_racelapanalysis_v01.pdf) and [Race History Chart](https://www.fia.com/sites/default/files/2026_21_usa_f1_r0_timing_racehistorychart_v01.pdf); Pirelli [race report and strategy evidence](https://press.pirelli.com/verstappen-wins-overtaking-spectacle-on-the-strip/). |
| Qatar 2026 | FIA [Final Race Classification, Document 50](https://www.fia.com/system/files/decision-document/2026_qatar_grand_prix_-_final_race_classification.pdf), [Race Lap Analysis](https://www.fia.com/sites/default/files/2026_22_qat_f1_r0_timing_racelapanalysis_v01.pdf), [Race Deleted Lap Times, Document 47](https://www.fia.com/system/files/decision-document/2026_qatar_grand_prix_-_infringement_-_race_deleted_lap_times.pdf) and [Race Control Messages](https://www.fia.com/sites/default/files/2026_22_qat_f1_r0_timing_raceracecontrolmessages_v01.pdf). |
| Abu Dhabi 2026 | FIA [Final Race Classification, Document 63](https://www.fia.com/system/files/decision-document/2026_abu_dhabi_grand_prix_-_final_race_classification.pdf), [Race Lap Analysis](https://www.fia.com/sites/default/files/2026_23_uae_f1_r0_timing_racelapanalysis_v01.pdf) and [Race History Chart](https://www.fia.com/sites/default/files/2026_23_uae_f1_r0_timing_racehistorychart_v01.pdf); [Formula 1 race result](https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/race-result); Pirelli [race report and tyre-strategy evidence](https://press.pirelli.com/verstappen-takes-abu-dhabi-win-with-a-two-stop-strategy/). |

The [2025 Las Vegas car-81 plank non-conformity decision](https://www.fia.com/system/files/decision-document/2025_las_vegas_grand_prix_-_infringement_-_car_81_-_technical_non-conformity_plank_assembly_corrected.pdf) explains why that edition is excluded from the primary Vegas fitting pool. Its observations remain identifiable for sensitivity work.

**[FastF1 3.9.2](https://github.com/theOehrly/Fast-F1/tree/v3.9.2)** provides historical data access and parsing; its [timing-data documentation](https://docs.fastf1.dev/core.html) explains fields. **[OpenF1](https://openf1.org/)** supplies saved historical Qatar records for laps, stints, weather and race control. Its [field documentation](https://openf1.org/docs/) identifies `date_start` as approximate. That limitation matters to Qatar's original precise-boundary gate. Neither software citation turns unresolved metadata into an accepted target.

## Numerical and storage software

- **NumPy:** [reduced QR](https://numpy.org/doc/stable/reference/generated/numpy.linalg.qr.html), [linear solve](https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html) and [SVD](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html) support fitting and diagnostics.
- **pandas, Matplotlib and SymPy:** [table operations](https://pandas.pydata.org/docs/), [scientific plotting](https://matplotlib.org/stable/) and [symbolic calculations](https://docs.sympy.org/latest/) support the notebook's presentation and checks.
- **Python standard library:** [JSON](https://docs.python.org/3/library/json.html), [Base64](https://docs.python.org/3/library/base64.html), [ZIP archives](https://docs.python.org/3/library/zipfile.html) and [hashlib](https://docs.python.org/3/library/hashlib.html) support portable storage and byte checks. The long encoded notebook literals are generated from this project's evidence; they were not copied from an external race-data repository.
- **[Espressif's portable Arduino CMake builder](https://github.com/espressif/arduino-esp32/blob/db8baeb47ca03bce18ad0e446a95b1c694b8f92f/tools/arduino_cmake.py), commit `db8baeb`:** a comparable Base64/ZIP packaging example. It supplies neither this project's Formula 1 observations nor its custom analysis.

These references identify documented methods and APIs. They do not claim that an outside project contains an exact copy of the implementation here.

## Related work and project record

**[Pitwall](https://github.com/Ark07Yad/pitwall), by Ark07Yad**, is related work on Formula 1 strategy and pace modelling. It is cited for context, without claiming a verbatim code import.

**Hakim Nizam's project evidence records** combine selected source observations, saved prediction issues, computed results and explanatory metadata. The public copies remove workstation-specific information for portability. The original frozen issues remain unchanged in the local submission archive; public-copy digests are identified separately from original-source hashes. JSON syntax checks and matching hashes do not independently prove the truth of observations or when a prediction was issued.

**[OpenAI Codex](https://openai.com/codex/)** assisted with custom implementation, numerical verification, plotting, drafting and repository preparation. See [AI_USE_RECORD.txt](AI_USE_RECORD.txt). The external data sources supply measurements; AI assistance is not cited as a replacement for those sources.

Third-party measurements and publications remain attributable to their respective owners. Full source PDF/HTML archives, the textbook, course notes, credentials and live-service authentication are not distributed in this public repository.
