import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

def show():
    st.subheader("🏢 Warehouse Dashboard")

    conn = get_connection()

    # Load data
    warehouses = pd.read_sql("SELECT * FROM warehouses", conn)
    inventory = pd.read_sql("SELECT * FROM inventory", conn)

    # =========================
    # 🔷 CALCULATE USAGE
    # =========================

    usage = inventory.groupby("warehouse_id")["stock_level"].sum().reset_index()
    usage.rename(columns={"stock_level": "used_capacity"}, inplace=True)

    df = warehouses.merge(usage, on="warehouse_id", how="left")
    df["used_capacity"] = df["used_capacity"].fillna(0)

    df["utilization_%"] = (df["used_capacity"] / df["capacity"]) * 100

    # =========================
    # 🔷 1. KPI SUMMARY (TOP)
    # =========================

    total_warehouses = len(df)
    total_capacity = df["capacity"].sum()
    total_used = df["used_capacity"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("🏢 Total Warehouses", total_warehouses)
    col2.metric("📦 Total Capacity", int(total_capacity))
    col3.metric("📊 Used Capacity", int(total_used))

    st.divider()

    # =========================
    # 🔷 2. CAPACITY VS USAGE
    # =========================

    st.subheader("📊 Capacity vs Usage")

    chart_df = df.set_index("warehouse_id")[["capacity", "used_capacity"]]
    st.bar_chart(chart_df)

    # =========================
    # 🔷 3. WAREHOUSE COMPARISON
    # =========================

    st.subheader("📊 Warehouse Comparison (Stock)")

    st.bar_chart(df.set_index("warehouse_id")["used_capacity"])

    # =========================
    # 🔷 4. UTILIZATION %
    # =========================

    st.subheader("📈 Utilization %")

    st.bar_chart(df.set_index("warehouse_id")["utilization_%"])

    # =========================
    # 🔷 5. ALERTS (VERY IMPORTANT)
    # =========================

    st.subheader("⚠ Alerts")

    overloaded = df[df["utilization_%"] > 90]
    underused = df[df["utilization_%"] < 30]

    if not overloaded.empty:
        st.error(f"🚨 {len(overloaded)} Overloaded Warehouses (>90%)")
        st.dataframe(overloaded)

    if not underused.empty:
        st.warning(f"⚠ {len(underused)} Underutilized Warehouses (<30%)")
        st.dataframe(underused)

    if overloaded.empty and underused.empty:
        st.success("✅ All warehouses operating efficiently")

    # =========================
    # 🔷 6. FINAL TABLE
    # =========================

    st.subheader("📋 Warehouse Details")

    display_df = df[[
        "warehouse_id",
        "location",
        "capacity",
        "used_capacity",
        "utilization_%"
    ]]

    def highlight(row):
        if row["utilization_%"] > 90:
            return ["background-color: red"] * len(row)
        elif row["utilization_%"] < 30:
            return ["background-color: orange"] * len(row)
        else:
            return ["background-color: lightgreen"] * len(row)

    st.dataframe(display_df.style.apply(highlight, axis=1))