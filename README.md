# DMV Rental Market Analysis

CSCI 6201 - Software Fundamentals, Fall 2026

## Overview

We analyze typical rental prices across the Washington, D.C. metropolitan area to help students and workers compare ZIP areas before searching for apartments. The project combines rent summaries, an interactive map, and a simple regression experiment.

## Team

- Lintao Mei (@Randolph-mei): repository and environment setup, data exploration, visualizations, model implementation and evaluation, and documentation with AI assistance.
- Harshvardhan Admuthe: project direction, discussions, plot interpretation, code review, and model testing.

## Research questions

1. How do typical rents vary across sampled DC, Virginia and Maryland ZIP codes?
2. Where are lower- and higher-rent ZIP areas located?
3. How well does August rent predict September rent for held-out ZIP codes, compared with simple baselines?

## Data and preparation

- [Zillow Research](https://www.zillow.com/research/data/): `data/Zip_zori_uc_sfrcondomfr_sm_month.csv`, Zillow Observed Rent Index (ZORI).
- [U.S. Census Gazetteer](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html): `data/2026_Gaz_zcta_national.txt`, representative coordinates for ZIP Code Tabulation Areas (ZCTAs).
- The supplied Zillow file has 8,340 ZIP rows and 141 monthly columns, January 2015 through September 2026. Historical coverage contains missing values.
- We select the Washington-Arlington-Alexandria metro and retain DC, VA and MD, excluding WV. September exploration includes 173 ZIPs; 172 match Census coordinates. ZIP 20526 has no matching coordinate.
- Modeling drops rows missing August or September rent, leaving 169 ZIPs. Each sample is a ZIP, the single feature is August 2026 rent, and the target is September 2026 rent.

## Methods and libraries

Python, pandas, Matplotlib, Folium and scikit-learn. `read_csv()` loads files, `dropna()` removes missing model values, and `merge()` matches geography. Loops and `sorted()` explore rents. Folium builds HTML with markers and popups. Linear Regression is a simple, interpretable baseline for a continuous target.

Data comes from downloaded files, without Zillow or Census data API calls. Folium generates the HTML; Python's `http.server` serves it locally. OpenStreetMap tiles and external browser resources require internet.

## Run the project

Open a terminal in the project root (the directory containing the Python scripts and `data`):

```bash
python -m pip install -r requirements.txt
python 01_load_rent.py
python 02_explore_rent.py
python 03_visualize_rent.py
python 04_predict_rent.py
python 05_test_rent.py
python 06_search_sort_rent.py
python 07_review_rent.py
python 08_evaluate_rent.py
python 09_report_rent.py
python 10_paper_results_rent.py
```

Run 08 before 09: 09 reads the CSV produced by 08. Run from the root because the earlier scripts use relative paths.

## How to Run

**Install the required libraries**

```bash
pip install pandas matplotlib folium
```

**Open the interactive rental map**

Start a local HTTP server from the project root directory:

```bash
python -m http.server 8000
```

Open the following URL in your browser:

http://localhost:8000/figures/03_rental_map.html

The map allows users to zoom in, explore different areas, and click markers to view rental information.

**To stop the server:** Return to the terminal and press `Ctrl + C`.

**Note:** Need Internet to Show the Figure 3 Background Map

Open [the local map](http://localhost:8000/figures/03_rental_map.html). Stop the server with Ctrl+C. GitHub's HTML file preview does not run the interactive map.

## Script guide

| Step | Purpose |
|---|---|
| 01 | Load and inspect rental data |
| 02 | Summarize rents and check geographic matches |
| 03 | Generate distribution, regional comparison and interactive map |
| 04 | Fit Linear Regression and report MAE and R-squared |
| 05 | Run basic data and regression unit tests |
| 06 | Search rents above a threshold and sort values |
| 07 | Review individual held-out prediction errors |
| 08 | Save test predictions and plot residuals |
| 09 | Read Step 08 CSV and produce a progress report |
| 10 | Compare baselines and prepare a metrics table, prediction plot and notes |

## Findings

September 2026 mean rent index across the 173 sampled ZIPs is $2,437.56; 26 ZIPs exceed $3,000. These are unweighted ZIP averages, not statewide or population-weighted averages.

![Rental distribution](figures/01_rental_distribution.png)
![Sampled ZIP average rent by state](figures/02_average_rent_by_state.png)

[Interactive map HTML](figures/03_rental_map.html): green below $2,000, orange $2,000 to below $3,000, red $3,000 or more.

### Regression comparison

All methods use the same 135 training and 34 testing ZIPs (`test_size=0.2`, `random_state=42`). The training-mean baseline uses only training targets. The August-unchanged method requires no fitting.

| Method | Test MAE ($) | Test R-squared |
|---|---:|---:|
| Training-mean baseline | 391.1711 | -0.1598 |
| Linear Regression | 16.5170 | 0.9972 |
| August unchanged | 15.6445 | 0.9974 |

MAE is average absolute error in dollars; smaller is better. R-squared measures fit relative to a test-set mean reference; it is not a percentage accuracy.

Linear Regression improves substantially on the training-mean baseline, but August unchanged has a lower MAE by $0.87 on this split. High R-squared alone does not demonstrate improvement over a strong simple baseline.

![Regression residuals](figures/08_rent_residuals.png)
![Actual versus predicted rent](figures/10_rent_actual_vs_predicted.png)

Residual means actual minus predicted: positive values indicate underprediction. In the actual-versus-predicted plot, points near the diagonal have smaller errors.

## Project Results

The current scripts generate five visualizations and five result files. Paths below are relative to the project root.

| Output file | Generated by | Description |
|---|---|---|
| [figures/01_rental_distribution.png](figures/01_rental_distribution.png) | 03 | September rental index distribution |
| [figures/02_average_rent_by_state.png](figures/02_average_rent_by_state.png) | 03 | Unweighted mean for sampled DMV ZIPs by state |
| [figures/03_rental_map.html](figures/03_rental_map.html) | 03 | Interactive ZIP rental map; open through the local server |
| [results/04_prediction_results.txt](results/04_prediction_results.txt) | 04 | Linear Regression sample counts, MAE and R-squared |
| [results/08_rent_predictions.csv](results/08_rent_predictions.csv) | 08 | Test ZIPs, actual and predicted rent, residuals and absolute errors |
| [figures/08_rent_residuals.png](figures/08_rent_residuals.png) | 08 | Residuals against predicted rent |
| [results/09_rent_project_report.txt](results/09_rent_project_report.txt) | 09 | Progress report calculated from the Step 08 CSV |
| [results/10_rent_paper_metrics.csv](results/10_rent_paper_metrics.csv) | 10 | MAE and R-squared for all three methods |
| [figures/10_rent_actual_vs_predicted.png](figures/10_rent_actual_vs_predicted.png) | 10 | Actual versus predicted September rent for test ZIPs |
| [results/10_rent_paper_notes.txt](results/10_rent_paper_notes.txt) | 10 | Comparison results, interpretation and limitations |

The folder also retains [figures/03_geographic_rent.png](figures/03_geographic_rent.png), a static geographic rent image from earlier work. The current Step 03 generates the interactive HTML map rather than regenerating that PNG.

Steps 01, 02, 05, 06 and 07 display their results in the terminal. Step 09 is a model progress report, not the complete final course report. Its next-step wording predates the baseline comparison completed in Step 10; use Step 10 for the latest comparison.

## Limitations and next steps

ZORI describes typical ZIP-level rents, not available apartments. Census points do not locate individual properties. We do not measure commute times, safety or housing availability. The random ZIP split evaluates one August/September pair, not future-month forecasting. Historical missingness also limits long-term comparisons.

The baseline comparison is complete. Next steps are to investigate high-error ZIPs and repeat evaluation on later months before claiming future forecasting ability.

## AI assistance and references

AI assisted with code drafting, explanations, debugging and documentation. Generated outputs were run and checked during development; team members remain responsible for understanding submitted work and accurately describing their contributions.

The structure follows the instructor's [Diabetes Regression examples](https://github.com/xqu/csci6201-f26-examples/tree/main/diabetes_regression), adapted to rental data. The August-unchanged baseline is an additional comparison for this project.
