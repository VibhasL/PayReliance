# PayReliance
Forecasting UPI Technical Failures Using Temporal Machine Learning and Bank Stability Scoring

**Byte Force | EDS CS5113** — 

- SE24UMCS049 — Vibhas Landeri
- SE24UMCS020 — Allada Sreesha
- SE24UMCS043 — Nadimatla Nymish
- SE24UARI113 — Harshini Telluri

## GitHub repository
[PayReliance](https://github.com/VibhasL/PayReliance)

## Project overview
Predict next-month bank-level technical decline percentages for UPI remitter banks using historical monthly statistics. This is not a prediction of individual transaction failures.

## Dataset
Source: [UPI payment failure economics dataset](https://github.com/MuhamedRezin/upi-payment-failure-economics), derived from [NPCI UPI ecosystem statistics](https://www.npci.org.in/what-we-do/upi/upi-ecosystem-statistics). The included raw bank-month file has 5,800 records; the remitter subset has 2,900. Cleaning excludes two conflicting duplicate bank-month records, converts rate fractions to percentages and retains missing months as gaps. The cleaned dataset contains 2,898 observations across 69 banks, August 2021–May 2026. See the [report](Report/PayReliance_Final_Report.pdf) for details and references.

## Setup and execution
Use Python 3.10 or later. From the repository root:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Open and run all cells in these notebooks in order, from the repository root or Code directory:

1. `Code/PayReliance_Preprocessing.ipynb`
2. `Code/PayReliance_EDA.ipynb`
3. `Code/PayReliance_Feature_Engineering.ipynb`
4. `Code/PayReliance_Model_Training.ipynb`
5. `Code/PayReliance_Bank_Stability.ipynb`
6. `Code/PayReliance_Evaluation.ipynb`

The remitter subset is provided as the preprocessing input. Model training, stability and evaluation also have equivalent Python scripts in Code. Outputs are written to Datasets, Results and Graphs. The model training notebook uses the final six target months for testing and preceding six for validation; its split supersedes the exploratory split in feature engineering.

## Methodology
Calendar-aware lag and rolling features, transaction volume and business decline rates are used to forecast next-month technical decline. Models are persistence, linear regression, random forest and gradient boosting. The descriptive stability score combines percentile ranks of historical mean and standard deviation of technical decline, with equal weights and at least 12 observations per bank. It is not a live reliability guarantee or a model input.

## Results
Held-out test metrics (MAE and RMSE in percentage points):

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Persistence | 0.355 | 0.749 | 0.042 |
| Linear regression | 0.535 | 0.759 | 0.015 |
| Random forest | 0.399 | 0.697 | 0.170 |
| Gradient boosting | 0.488 | 0.800 | -0.093 |

Persistence has the lowest MAE; random forest has the lowest RMSE and highest R². RMSE gives greater weight to large errors. The models do not uniformly outperform persistence.

![Model comparison](Graphs/model_comparison.png)
![Monthly technical decline](Graphs/01_monthly_trends.png)
![Top banks by volume](Graphs/02_top_banks.png)
![Volume versus decline](Graphs/03_volume_vs_decline.png)
![Correlation heatmap](Graphs/04_correlation_heatmap.png)

See [metrics](Results/model_metrics.csv), [predictions](Results/predictions.csv), [stability rankings](Results/bank_stability.csv) and [bank errors](Results/bank_errors.csv).

## Project Demonstration

[Watch the PayReliance Project Demonstration](https://drive.google.com/file/d/1-hqX_-EJG6Vt7pD33rDMls2dx-OsJBXz/view?usp=sharing)

## Documentation
- [Final report](Report/PayReliance_Final_Report.pdf)
- [Literature review](Report/PayReliance_Literature_Review.pdf)
- [Presentation](PayReliance_Presentation_Final.pptx)

AI tools were used for code, analysis and documentation.
