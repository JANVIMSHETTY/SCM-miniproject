import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

def show():
    st.subheader("📦 Inventory Dashboard")

    conn = get_connection()

    # Load data
    inventory = pd.read_sql("SELECT * FROM inventory", conn)
    products = pd.read_sql("SELECT * FROM products", conn)
    warehouses = pd.read_sql("SELECT * FROM warehouses", conn)

    # Merge for better display
    df = inventory.merge(products, on="product_id", how="left")
    df = df.merge(warehouses, on="warehouse_id", how="left")  # 🔥 FIX

    # =========================
    # 🔷 A. INVENTORY SUMMARY
    # =========================

    total_inventory = df["stock_level"].sum()
    low_stock_count = len(df[df["stock_level"] < df["reorder_level"]])

    # 🔥 FIX: better overstock logic
    overstock_count = len(df[df["stock_level"] > df["reorder_level"] * 2])

    col1, col2, col3 = st.columns(3)

    col1.metric("📊 Total Inventory", int(total_inventory))
    col2.metric("⚠ Low Stock Items", low_stock_count)
    col3.metric("📦 Overstock Items", overstock_count)

    st.divider()

    # =========================
    # 🔷 B. STOCK PER PRODUCT
    # =========================

    st.subheader("📊 Stock per Product")

    product_stock = df.groupby("name")["stock_level"].sum()
    st.bar_chart(product_stock)

    # =========================
    # 🔷 C. LOW STOCK ALERT
    # =========================

    st.subheader("⚠ Low Stock Alert")

    low_stock = df[df["stock_level"] < df["reorder_level"]]

    if low_stock.empty:
        st.success("✅ No low stock items")
    else:
        st.dataframe(low_stock.style.applymap(
            lambda x: "background-color: red" if isinstance(x, (int, float)) else "",
            subset=["stock_level"]
        ))

    # =========================
    # 🔷 D. WAREHOUSE-WISE STOCK (FIXED)
    # =========================

    st.subheader("🏢 Warehouse-wise Stock")

    warehouse_stock = df.groupby("location")["stock_level"].sum()  # 🔥 FIX
    st.bar_chart(warehouse_stock)

    # =========================
    # 🔷 E. CATEGORY DISTRIBUTION
    # =========================

    st.subheader("📊 Category Distribution")

    category_stock = df.groupby("category")["stock_level"].sum()
    st.bar_chart(category_stock)

    # =========================
    # 🔷 F. DETAILED TABLE
    # =========================

    st.subheader("📋 Detailed Inventory Table")

    display_df = df[[
        "product_id", "name", "location", "stock_level", "reorder_level"
    ]]  # 🔥 FIX: show location instead of warehouse_id

    def highlight(row):
        if row["stock_level"] < row["reorder_level"]:
            return ["background-color: red"] * len(row)
        else:
            return ["background-color: lightgreen"] * len(row)

    st.dataframe(display_df.style.apply(highlight, axis=1))