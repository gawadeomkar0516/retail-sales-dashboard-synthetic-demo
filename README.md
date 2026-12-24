# retail-sales-dashboard-synthetic-demo

An interactive Streamlit dashboard to analyze sales trends and store and department performance, demonstrated on synthetic weekly data for 2022-2027.

> **Note:** All data in this repository is randomly generated. It is not real sales data. `Predicted_Sales` is simulated and does not come from a trained model, so the accuracy metrics shown are not real model results.

## Features

- Filters for store, department, date range and holiday weeks
- KPI cards: total sales, average weekly sales, predicted sales, MAPE
- Weekly actual vs predicted sales chart
- Forecast error view with MAE, RMSE and MAPE
- Holiday vs non-holiday comparison
- Top stores and departments
- Sales vs temperature, fuel price, CPI and unemployment
- Raw data viewer

## Tech Stack

Python, Pandas, NumPy, Plotly, Statsmodels, Streamlit

## Dataset

| Item | Value |
|---|---|
| Type | Synthetic (randomly generated) |
| Period | January 2022 to December 2027, weekly |
| Stores | 10 |
| Departments | 10 |
| Rows | 31,300 |

## Project Structure

```text
.
├── app.py                        # Streamlit dashboard
├── generate_synthetic_data.py    # Creates the synthetic data
├── forecast_output.csv           # Actual and simulated predicted sales
├── clean_data/
│   └── clean_data.csv            # Synthetic sales and external factors
├── requirements.txt
├── RUN_DASHBOARD.bat             # One-click run on Windows
└── README.md
```

## How to Run

```bash
git clone https://github.com/gawadeomkar0516/retail-sales-dashboard-synthetic-demo.git
cd retail-sales-dashboard-synthetic-demo
pip install -r requirements.txt
streamlit run app.py
```

The dashboard opens at `http://localhost:8501`.

On Windows, you can also double-click `RUN_DASHBOARD.bat`.

To regenerate the data:

```bash
python generate_synthetic_data.py
```

**Omkar Gawade**, 
Data Scientist
GitHub: [gawadeomkar0516](https://github.com/gawadeomkar0516)
