import pandas as pd
from sqlalchemy import create_engine
import os

os.chdir(r"D:/E-Commerce SQL Analytics + Power BI Dashboard/ecommerce-sql-analytics")

engine = create_engine('postgresql://postgres:721365@localhost:5432/ecommerce_db')

files = {
    'orders':      'data/olist_orders_dataset.csv',
    'order_items': 'data/olist_order_items_dataset.csv',
    'customers':   'data/olist_customers_dataset.csv',
    'products':    'data/olist_products_dataset.csv',
    'sellers':     'data/olist_sellers_dataset.csv',
    'payments':    'data/olist_order_payments_dataset.csv',
}

for table, filepath in files.items():
    df = pd.read_csv(filepath)
    df.to_sql(table, engine, if_exists='replace', index=False)
    print(f"✅ Loaded {table} — {len(df)} rows")

print("\n🎉 All tables loaded successfully!")