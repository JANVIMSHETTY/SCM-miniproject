import streamlit as st
import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from utils.db_connection import get_connection

def show():
    st.subheader("📦 Orders Dashboard")

    conn = get_connection()

    # Load data
    orders = pd.read_sql("SELECT * FROM orders", conn)
    products = pd.read_sql("SELECT * FROM products", conn)

    # Merge product names
    df = orders.merge(products, on="product_id", how="left")

    df["order_date"] = pd.to_datetime(df["order_date"])

    # =========================
    # 🔷 1. KPI SUMMARY
    # =========================

    total_orders = len(df)
    delivered = len(df[df["status"] == "Delivered"])
    delayed = len(df[df["status"] == "Delayed"])
    pending = len(df[df["status"] == "Pending"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📦 Total Orders", total_orders)
    col2.metric("✅ Delivered", delivered)
    col3.metric("⏱ Delayed", delayed)
    col4.metric("🕒 Pending", pending)

    st.divider()

    # =========================
    # 🔷 2. ORDERS TREND (FIXED)
    # =========================

    st.subheader("📈 Orders Trend")

    trend = df.groupby("order_date")["quantity"].sum().sort_index()

    st.line_chart(trend)

    # =========================
    # 🔷 3. DELAY ANALYSIS
    # =========================

    st.subheader("📊 Delay Analysis")

    st.bar_chart(df["status"].value_counts())

    # =========================
    # 🔷 4. PRODUCT-WISE ORDERS
    # =========================

    st.subheader("📦 Product-wise Orders")

    product_orders = df.groupby("name")["quantity"].sum()
    st.bar_chart(product_orders)

    st.divider()

    # =========================
    # 🔷 5. PRODUCT-WISE ARIMA FORECAST (FIXED)
    # =========================

    st.subheader("🤖 Product Demand Forecast (ARIMA)")

    product_list = df["name"].unique()
    selected_product = st.selectbox("Select Product", product_list)

    product_df = df[df["name"] == selected_product]

    forecast_df = product_df.groupby("order_date")["quantity"].sum().reset_index()
    forecast_df = forecast_df.sort_values("order_date")

    # Convert to time series
    ts = forecast_df.set_index("order_date")["quantity"]

    # 🔥 FIX: make continuous daily data
    ts = ts.asfreq("D").fillna(0)

    if len(ts) < 7 or ts.nunique() == 1:
        st.warning("Not enough variation/data for ARIMA forecasting")
    else:
        try:
            model = ARIMA(ts, order=(2, 1, 2))
            model_fit = model.fit()

            forecast = model_fit.forecast(steps=30)

            future_dates = pd.date_range(
                start=ts.index.max(),
                periods=31
            )[1:]

            pred_df = pd.DataFrame({
                "order_date": future_dates,
                "demand": forecast.values
            })

            # Fix negative predictions
            pred_df["demand"] = pred_df["demand"].clip(lower=0)

            # Combine actual + predicted
            actual_df = ts.reset_index()
            actual_df.columns = ["order_date", "demand"]

            combined = pd.concat([actual_df, pred_df])

            st.line_chart(combined.set_index("order_date")["demand"])

            st.success(f"📊 ARIMA Forecast for {selected_product} (next 30 days)")

        except Exception as e:
            st.error(f"ARIMA Error: {e}")

    # =========================
    # 🔷 6. ORDER TABLE
    # =========================

    st.subheader("📋 Orders Table")

    st.dataframe(df[
        ["order_id", "name", "quantity", "status", "order_date"]
    ])