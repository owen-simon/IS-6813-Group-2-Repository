# IS-6813-Group-2-Repository

## Project Overview

This project was conducted in partnership with PBS Utah to develop a data-driven approach to identifying prospective major donors. Following reductions in federal funding, PBS Utah faces an increased need to strengthen its fundraising efforts and strategically allocate its donor outreach resources.

Using synthetic constituent data, this project evaluated historical giving activity, solicitation history, and Passport engagement to develop a predictive modeling framework that identifies constituents most likely to reach the major donor threshold in the following fiscal year.

## Business Objective

The primary objective was to help PBS Utah identify and prioritize prospective major donors, allowing development staff to focus their limited time and resources on constituents with the greatest predicted likelihood of reaching $1,200 in annual recognized giving.

## Analytical Approach

The project consisted of exploratory data analysis, feature engineering, predictive modeling, and dashboard development.

Five classification algorithms were evaluated across five predictor configurations, resulting in 25 algorithm and feature configuration combinations. Models were evaluated using chronological validation, with Average Precision serving as the primary performance metric due to the rarity of major donor conversions.

The three highest-performing configurations during development were subsequently evaluated using FY2025 constituent characteristics and FY2026 outcomes. **Elastic Net** with the **All Predictors** configuration was selected based on its confirmation performance.

## Key Findings

- **Current donors represent a more concentrated prospect pool.** Restricting the prospect population to current donors reduced the historical development prospect pool by 79.2% while retaining 91.3% of major donor conversions.
- **Prospect selection improved predictive performance.** Restricting the prospect pool to current donors increased the benchmark logistic regression model's Average Precision by approximately 58%.
- **Predictive modeling demonstrated strong prospect prioritization.** The selected Elastic Net model achieved an Average Precision of 0.2961 when evaluated using FY2025 constituent characteristics and FY2026 outcomes.
- **Major donor conversions were concentrated among highly ranked prospects.** Of the 32,886 eligible constituents, 80 reached the major donor threshold in FY2026. The 500 highest-ranked prospects captured 55 of these conversions, representing 68.75% of all observed conversions within approximately 1.52% of the eligible prospect population.

## Business Value

The predictive modeling framework demonstrates how PBS Utah could use existing constituent information to support a more targeted and efficient fundraising strategy.

Rather than reviewing thousands of eligible constituents, development staff could prioritize a smaller, ranked prospect list based on available outreach capacity. This approach could reduce manual prospect identification efforts, improve resource allocation, and support more informed fundraising decisions.

An interactive Streamlit dashboard was developed to translate the model's predictions into an actionable tool. The dashboard allows staff to adjust prospect list sizes, evaluate constituent giving characteristics, and export prioritized prospect lists for further review and outreach planning.

## Limitations and Future Recommendations

This project was conducted using synthetic constituent data. Consequently, the reported model performance, predictor relationships, and major donor conversion patterns may not accurately represent PBS Utah's actual donor population.

The results should be interpreted as a demonstration of the feasibility and potential business value of predictive donor identification rather than definitive findings about actual constituent behavior.

Before operational implementation, PBS Utah should:

- Train and evaluate the predictive modeling framework using actual constituent data.
- Assess predictive performance on an independent fiscal-year population.
- Reevaluate predictor importance and probability calibration.
- Establish a recurring process for generating updated fiscal-year predictions.
- Implement appropriate data privacy, security, and access controls.
- Evaluate the effectiveness of model-informed donor outreach.

The predictive model is intended to supplement professional fundraising judgment rather than replace it.

## Repository Contents

| Deliverable | Description |
|---|---|
| Business Problem Statement | Defines the business challenge, analytical objectives, and project scope. |
| EDA Notebook | Examines constituent characteristics, historical giving patterns, and major donor conversions. |
| Modeling Notebook | Documents feature engineering, model development, evaluation, selection, and interpretation. |
| Presentation Slides | Summarizes the analytical approach, key findings, and business recommendations. |
| Streamlit Dashboard | Provides an interactive interface for reviewing and prioritizing prospective major donors. |

*Project datasets are not included in this repository.*

## PBS Utah Major Donor Prospect Dashboard

An interactive Streamlit dashboard was developed to help PBS Utah identify, evaluate, and prioritize prospective major donors using
the selected predictive model.

The dashboard currently displays FY2026 major donor conversion predictions based on FY2025 constituent characteristics. It is designed to accommodate future fiscal-year predictions as updated model outputs become available.

### Initial Setup

Python must be installed before running the dashboard. The application was developed and tested using Python 3.14. The following setup instructions are intended for Windows users.

1. Clone or download this repository.

2. Open a terminal and navigate to the Dashboard directory:

   ```powershell
   cd Dashboard
   ```

3. Create a Python virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Install the required Python dependencies:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

### Dashboard Data

The dashboard uses the `prospects.csv` file generated by the **Dashboard Data Export** section of `Modeling.qmd`.

The file must be located at:

`Dashboard/data/prospects.csv`

In accordance with project submission requirements, the exported dataset is not included in the GitHub repository.

Users may generate the file by executing the modeling document with the required source data and R dependencies or obtain the exported dataset separately.

Once the exported dataset is available, users do not need to execute the modeling document to launch or interact with the dashboard.

### Launching the Dashboard

From the Dashboard directory, run:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

The dashboard should automatically open in the default web browser.
If it does not, navigate to:

http://localhost:8501

Once the application is running, users can interact with the dashboard directly through their web browser. The terminal must remain open while the dashboard is in use.

To stop the dashboard, press `Ctrl + C` in the terminal.

### Accessing the Dashboard Again

The virtual environment and Python dependencies only need to be
installed during the initial setup.

For subsequent sessions, open a terminal from the repository root
and run:

```powershell
cd Dashboard
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

### Updating Predictions

The dashboard reads fiscal-year identifiers and predicted probabilities directly from the exported dataset.

To display predictions for a future fiscal year:

1. Update the source data with the latest available fiscal-year
   information.
2. Update and execute the modeling and scoring workflow to generate
   predictions for the desired fiscal year.
3. Export the updated prospect dataset.
4. Replace `Dashboard/data/prospects.csv`.
5. Restart the Streamlit application.

Changes to the selected predictive model, algorithm, hyperparameters, or feature configuration do not require modifications to the dashboard application, provided the exported dataset retains the required structure. Model training, selection, and prediction generation are handled independently of the dashboard.

Generating predictions for future fiscal years requires an updated scoring workflow that does not depend on observed outcomes for the prediction year.