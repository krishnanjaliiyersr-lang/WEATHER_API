import streamlit as st
import numpy as np
import pandas as pd

# Title
st.title("Weather Forecasting App")

# Read CSV file
data = pd.read_csv("data/raw_data.csv")

# Convert date column to datetime
data["datetime"] = pd.to_datetime(data["date"], unit="s")

# Rain chart
st.line_chart(data, x="datetime", y="rain")

# Subheader
st.subheader("Forecasted Weather Metrics for Tomorrow")

# Create 2 columns
col1, col2 = st.columns(2)

# Temperature metric
col1.metric(
    "Temperature",
    np.round(data["temperature_2m"].mean(), 2)
)

# Rain metric
col2.metric(
    "Rain",
    np.round(data["rain"].mean(), 2)
)