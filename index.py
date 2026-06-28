import sqlite3
import pandas as pd

conn = sqlite3.connect('demand.db')
print('Connected to database...')

print('Loading massive CSV into Pandas...')
df_real_data= pd.read_csv(r'C:\Users\abhis\OneDrive\Desktop\Python\Data Science\Future predict project\train.csv')

df_real_data = df_real_data.rename(columns={
    'date': 'sale_date',
    'store': 'store_id',
    'item': 'product_id',
    'sales': 'units_solds'
})

print('Pushing entire 900k+ rows to SQLite Database...')
df_real_data.to_sql('daily_sales', conn, if_exists='replace', index=False)

print('Success! Your real Kaggle data is now live in the database..')
conn.close()