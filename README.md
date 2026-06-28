# Retail Demand Forecasting & Analytics Engine

## The Business Problem
Retailers lose millions annually due to stockouts and overstocking. This project aims to optimize inventory management by accurately forecasting future product demand based on historical seasonal trends.

## The Technical Approach
This project processes over 900,000 rows of historical retail transactions to predict future inventory demand.
* **Database Pipeline:** Built an automated ETL workflow using Python and `SQLite` to ingest and clean raw Kaggle transactional data without relying on heavy cloud infrastructure.
* **Data Extraction:** Utilized advanced `SQL Window Functions` to aggregate daily transactions into weekly sales metrics and calculate a rolling 4-week historical average.
* **Forecasting & Evaluation:** Engineered predictive time-series features using `Pandas` and evaluated model accuracy, achieving a highly accurate baseline Mean Absolute Error (MAE) of **15.12 units** per week.
* **Visualization:** Designed an executive-level dashboard using `Matplotlib` and `Seaborn` to highlight massive seasonal demand spikes and visually track model accuracy.

## Visual Insights
*(Notice the significant seasonal spikes occurring every summer, demonstrating the need for dynamic inventory scaling)*

![Demand Forecast Chart](demand_forecast_item1.png)