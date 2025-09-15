import psycopg2
import pandas as pd
import streamlit as st

conn = psycopg2.connect(
    host = "postgres",
    database = "finance_db",
    user = "postgres",
    password = "18082005",
    port = 5432
)

query = "SELECT * FROM mart.fact_sales_debt"
df = pd.read_sql(query,conn)

st.title("Sales and Debt Dashboard")

st.subheader("Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(df))
col2.metric("Total Sales", f"{df['sales_amount'].sum():,.0f}USD")
col3.metric("Total Debt", f"{df['debt_amount'].sum():,.0f}USD")

st.subheader("Sales by Product Category")
sales_by_cat = df.groupby("product_category")["sales_amount"].sum().reset_index()
st.bar_chart(sales_by_cat, x="product_category", y="sales_amount")

st.subheader("Debt Over Time")
debt_by_date = df.groupby("transaction_date")["debt_amount"].sum().reset_index()
st.line_chart(debt_by_date, x="transaction_date", y="debt_amount")

st.subheader("Top Customers by Debt")
top_customers = df.groupby("customer_id")["debt_amount"].sum().reset_index().sort_values(by="debt_amount", ascending=False).head(10)
st.dataframe(top_customers)

st.subheader("Raw Data")
st.dataframe(df)