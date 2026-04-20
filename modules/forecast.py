import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
from utils.db_connection import get_connection

def show():
    st.subheader("📈 Demand Forecast")

    conn = get_connection()
    df = pd.read_sql("SELECT * FROM orders", conn)

    df["order_date"] = pd.to_datetime(df["order_date"])
    df = df.groupby("order_date").size().reset_index(name="orders")

    X = np.arange(len(df)).reshape(-1, 1)
    y = df["orders"]

    model = LinearRegression()
    model.fit(X, y)

    future = np.arange(len(df), len(df) + 7).reshape(-1, 1)
    predictions = model.predict(future)

    st.line_chart(df.set_index("order_date"))

    st.write("📊 Predicted Orders (Next 7 Days):")
    st.write(predictions)