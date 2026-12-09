import pandas as pd
import streamlit as st

st.set_page_config(page_title="Store KPI Dashboard", layout="wide")
st.title("Store KPI Dashboard")

# 1. Load the data (one row = one order)
df = pd.read_csv("data/orders.csv", parse_dates=["order_date"])

# 2. Filter: choose a region (or "All")
region = st.selectbox("Region", ["All"] + sorted(df["region"].unique()))
if region != "All":
    df = df[df["region"] == region]

# 3. KPIs for yesterday (= the last day in the data)
yesterday = df["order_date"].max()
yesterday_orders = df[df["order_date"] == yesterday]

revenue = yesterday_orders["revenue"].sum()
orders = len(yesterday_orders)
avg_order_value = revenue / orders

st.subheader(f"Yesterday: {yesterday:%d.%m.%Y}")
col1, col2, col3 = st.columns(3)
col1.metric("Total revenue", f"€{revenue:,.2f}")
col2.metric("Orders", orders)
col3.metric("Avg. order value", f"€{avg_order_value:,.2f}")

# 4. Line chart: daily revenue over the last 30 days
last_30_days = df[df["order_date"] > yesterday - pd.Timedelta(days=30)]
daily_revenue = last_30_days.groupby("order_date")["revenue"].sum()

st.subheader("Daily revenue (last 30 days)")
st.line_chart(daily_revenue)

# 5. Bar chart: revenue by product category
category_revenue = last_30_days.groupby("category")["revenue"].sum()

st.subheader("Revenue by category (last 30 days)")
st.bar_chart(category_revenue)
