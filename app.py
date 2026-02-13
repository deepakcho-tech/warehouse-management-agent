import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from forecasting import forecast_demand
from reorder_agent import reorder_point, check_stock
from abc_analysis import abc_classification

st.set_page_config(page_title="Warehouse Agent", layout="wide")

st.title("📦 Warehouse Management AI Agent")

# Load Data
df = pd.read_csv("inventory.csv")

st.subheader("📋 Current Inventory")
st.dataframe(df)

# ===============================
# Forecast Section
# ===============================
st.subheader("📊 Demand Forecasting")

df["Forecast"] = df["Sales"].apply(forecast_demand)

st.dataframe(df[["SKU", "Sales", "Forecast"]])

# Graph
fig = plt.figure()
plt.bar(df["SKU"], df["Forecast"])
plt.title("Forecasted Demand")
plt.xlabel("SKU")
plt.ylabel("Forecast")
st.pyplot(fig)

# ===============================
# Reorder Agent
# ===============================
st.subheader("🔁 Reorder Analysis")

alerts = []

reorder_levels = []

for index, row in df.iterrows():
    daily_demand = row["Forecast"] / 30
    reorder_lvl = reorder_point(daily_demand, row["Lead_Time"])
    reorder_levels.append(reorder_lvl)

    status = check_stock(row["Stock"], reorder_lvl)

    if status == "REORDER REQUIRED":
        alerts.append(f"{row['SKU']} needs reorder!")

df["Reorder_Level"] = reorder_levels

st.dataframe(df[["SKU", "Stock", "Reorder_Level"]])

# Alerts
st.subheader("🚨 Stock Alerts")

if alerts:
    for alert in alerts:
        st.error(alert)
else:
    st.success("No stockout risk detected!")

# ===============================
# ABC Analysis
# ===============================
st.subheader("📊 ABC Classification")

abc_df = abc_classification(df)

st.dataframe(abc_df[["SKU", "Category"]])

