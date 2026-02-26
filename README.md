# 🛒 E-Commerce SQL Analytics & Power BI Dashboard

## Problem Statement
Analyzed 113,000+ real Brazilian e-commerce transactions to uncover 
revenue drivers, regional performance, delivery issues, and customer segments.

## Architecture
CSV Data → Python (pandas) → PostgreSQL → SQL Analysis → Power BI Dashboard

## Tech Stack
- PostgreSQL — data storage and SQL analysis
- Python (pandas, sqlalchemy) — data ingestion
- SQL — CTEs, window functions, joins, subqueries
- Power BI — interactive dashboard

## Key Findings
- Beauty & Health is the #1 revenue category at R$1.26M (9.38% of total)
- Orders grew 6x from 2016 to 2018 showing strong business growth
- 87.82% of customers are Low Value — major upsell opportunity
- Some seller states average 13+ days delivery delay

## Dashboard Visuals
1. Total Revenue KPI Card
2. Total Orders KPI Card
3. Top 10 Revenue Categories (Bar Chart)
4. Monthly Order Trend (Line Chart)
5. AVG Delivery Delay by State (Table)
6. Customer Segment Distribution (Donut Chart)
7. Filter by Customer State (Slicer)

## How to Run
1. Clone this repo
2. Activate venv: `venv\Scripts\activate`
3. Install packages: `pip install pandas sqlalchemy psycopg2-binary`
4. Create PostgreSQL database: `CREATE DATABASE ecommerce_db;`
5. Run: `python notebooks/load_data.py`
6. Run SQL files in `/sql` folder in order
7. Open `dashboard/ecommerce_dashboard.pbix` in Power BI Desktop

## Dataset
Brazilian E-Commerce Public Dataset by Olist — Kaggle
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce