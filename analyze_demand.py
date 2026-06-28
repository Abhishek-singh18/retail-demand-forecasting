import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

conn = sqlite3.connect('demand.db')

query = """
WITH WeeklySales AS (
    SELECT 
        strftime('%Y-%W', sale_date) AS year_week,
        MIN(sale_date) AS week_start,
        SUM(units_solds) AS total_weekly_sales
    FROM daily_sales
    WHERE product_id = 1 AND store_id = 1
    GROUP BY year_week
)
SELECT 
    week_start,
    total_weekly_sales,
    -- SQL Window Function calculating a rolling 4-week average
    ROUND(AVG(total_weekly_sales) OVER (
        ORDER BY week_start 
        ROWS BETWEEN 3 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_4wk
FROM WeeklySales;
"""

# 3. Read the SQL results directly into a Pandas DataFrame
df_weekly = pd.read_sql_query(query, conn)
conn.close()

# 4. Preview the clean, aggregated time-series data
print("--- Extracted Weekly Demand for Item 1 at Store 1 ---")
print(df_weekly.head(15))

#visualization
sns.lineplot(x='week_start', y='total_weekly_sales', data= df_weekly, label='Raw Weekly Sales', color='lightblue', alpha=0.7)
sns.lineplot(x='week_start', y='moving_avg_4wk', data = df_weekly, label='4-week moving average', color='darkorange', linewidth=2.5)
plt.title('Demand Forecasting: Weekly sales vs 4 week trend', fontsize = 14)
plt.xlabel('Data (year-week)', fontsize = 12)
plt.ylabel('Units Sold', fontsize = 12)
plt.xticks(df_weekly['week_start'][::25], rotation=45)
plt.savefig('demand_forecast_item1.png', dpi=300, bbox_inches='tight')
plt.tight_layout()
plt.show()

#adding new column
df_weekly['forecast_next_week']= df_weekly['moving_avg_4wk'].shift(1)
print(df_weekly.head(10))

df_clean = df_weekly.dropna()
print(df_clean.head())

mae = (df_clean['forecast_next_week'] - df_clean['total_weekly_sales']).abs().mean()
print(f'MAE Absolute Error: {mae}')