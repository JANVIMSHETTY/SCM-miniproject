import streamlit as st

# Import only required modules
from modules import overview, inventory, orders, warehouse

# Page config
st.set_page_config(
    page_title="SCM Dashboard",
    layout="wide"
)

# Title
st.title("📊 Centralized Supply Chain Dashboard")

# Sidebar navigation
st.sidebar.title("📂 Navigation")

page = st.sidebar.selectbox(
    "Select Page",
    [
        "Overview",
        "Inventory",
        "Orders",
        "Warehouse"
    ]
)

# =========================
# 🔷 ROUTING
# =========================

try:
    if page == "Overview":
        overview.show()

    elif page == "Inventory":
        inventory.show()

    elif page == "Orders":
        orders.show()

    elif page == "Warehouse":
        warehouse.show()

except Exception as e:
    st.error("❌ Error loading page")
    st.write(e)