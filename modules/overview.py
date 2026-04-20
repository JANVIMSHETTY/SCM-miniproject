import streamlit as st
from utils.db_connection import get_connection
import pandas as pd

def show():
    st.subheader("📊 Executive Overview Dashboard")

    try:
        conn = get_connection()
        
        # Load data
        orders = pd.read_sql("SELECT * FROM orders", conn)
        inventory = pd.read_sql("SELECT * FROM inventory", conn)
        products = pd.read_sql("SELECT * FROM products", conn)
        warehouses = pd.read_sql("SELECT * FROM warehouses", conn)

        # Merge
        df = inventory.merge(products, on="product_id", how="left")

        # =========================
        # 🔷 KPI CARDS
        # =========================

        total_orders = len(orders)
        total_inventory = inventory["stock_level"].sum()
        delayed_orders = len(orders[orders["status"] == "Delayed"])
        total_warehouses = len(warehouses)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("📦 Total Orders", total_orders)
        col2.metric("📊 Total Inventory", int(total_inventory))
        col3.metric("⏱ Delayed Orders", delayed_orders)
        col4.metric("🏢 Warehouses", total_warehouses)

        st.divider()

        # =========================
        # 🔷 ORDERS TREND (FIXED)
        # =========================

        st.subheader("📈 Orders Trend")

        orders["order_date"] = pd.to_datetime(orders["order_date"])

        # 🔥 IMPORTANT FIX
        trend = orders.groupby("order_date")["quantity"].sum().sort_index()

        st.line_chart(trend)

        # =========================
        # 🔷 INVENTORY CATEGORY
        # =========================

        st.subheader("📊 Inventory by Category")

        category_stock = df.groupby("category")["stock_level"].sum()
        st.bar_chart(category_stock)

        st.divider()

        # =========================
        # 🔷 ALERTS
        # =========================

        st.subheader("⚠ Alerts & Issues")

        # Low stock
        low_stock = inventory[inventory["stock_level"] < inventory["reorder_level"]]

        if not low_stock.empty:
            st.error(f"⚠ {len(low_stock)} Low Stock Items Detected")
            st.dataframe(low_stock)
        else:
            st.success("✅ No low stock issues")

        # Delayed
        delayed = orders[orders["status"] == "Delayed"]

        if not delayed.empty:
            st.error(f"⚠ {len(delayed)} Delayed Orders")
            st.dataframe(delayed)
        else:
            st.success("✅ No delayed orders")

    except Exception as e:
        st.error("❌ ERROR IN OVERVIEW")
        st.write(e)