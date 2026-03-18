import os

import joblib
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="DV Stock Dashboard",
    layout="wide"
)

# ---------------- PATH ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data", "ml_ready_data.csv")
model_path = os.path.join(BASE_DIR, "models", "stock_model.pkl")

df = pd.read_csv(data_path)
model = joblib.load(model_path)

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

# ---------------- HEADER ----------------
st.markdown("""
# DV Stock Market Dashboard
### Developed by Daksh Vasani | M.Sc Data Science
""")

# ---------------- SIDEBAR ----------------
st.sidebar.title("Settings")

# stock selection (if multi stock dataset)
if "Ticker" in df.columns:
    stock_list = df["Ticker"].unique()
    selected_stock = st.sidebar.selectbox("Select Stock", stock_list)
    df = df[df["Ticker"] == selected_stock]
else:
    st.sidebar.write("Single stock dataset loaded")

# date filter
start_date = st.sidebar.date_input("Start Date", df["Date"].min())
end_date = st.sidebar.date_input("End Date", df["Date"].max())

filtered_df = df[(df["Date"] >= str(start_date)) & (df["Date"] <= str(end_date))]

# ---------------- KPI ----------------
col1, col2, col3 = st.columns(3)

latest_price = float(filtered_df["Close"].iloc[-1])
prev_price = float(filtered_df["Close"].iloc[-2])
change = latest_price - prev_price

col1.metric("Current Price", f"{latest_price:.2f}", f"{change:.2f}")
col2.metric("Volume", int(filtered_df["Volume"].iloc[-1]))
col3.metric("Volatility", f"{filtered_df['Volatility'].iloc[-1]:.4f}")

# ---------------- PRICE CHART ----------------
st.subheader("Price Trend")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=filtered_df["Date"],
    y=filtered_df["Close"],
    name="Close Price",
    line=dict(color="#00FFB3", width=3)
))

fig.add_trace(go.Scatter(
    x=filtered_df["Date"],
    y=filtered_df["MA_20"],
    name="MA 20",
    line=dict(color="orange")
))

fig.add_trace(go.Scatter(
    x=filtered_df["Date"],
    y=filtered_df["MA_50"],
    name="MA 50",
    line=dict(color="red")
))

fig.update_layout(template="plotly_dark", height=500)

st.plotly_chart(fig, use_container_width=True)

# ---------------- RSI ----------------
st.subheader("RSI Indicator")

fig_rsi = go.Figure()

fig_rsi.add_trace(go.Scatter(
    x=filtered_df["Date"],
    y=filtered_df["RSI"],
    name="RSI",
    line=dict(color="purple")
))

fig_rsi.add_hline(y=70, line_dash="dash", line_color="red")
fig_rsi.add_hline(y=30, line_dash="dash", line_color="green")

fig_rsi.update_layout(template="plotly_dark", height=300)

st.plotly_chart(fig_rsi, use_container_width=True)

# ---------------- VOLUME ----------------
st.subheader("Volume Analysis")

fig_vol = go.Figure()

fig_vol.add_trace(go.Bar(
    x=filtered_df["Date"],
    y=filtered_df["Volume"],
    name="Volume",
    marker_color="#FFA500"
))

fig_vol.update_layout(template="plotly_dark", height=300)

st.plotly_chart(fig_vol, use_container_width=True)

# ---------------- PREDICTION ----------------
st.subheader("DV Prediction")

features = [
    "MA_20", "MA_50", "EMA_20",
    "RSI", "MACD", "MACD_Signal",
    "Volatility", "Lag_1", "Lag_2",
    "Momentum", "Log_Return"
]

latest = filtered_df.tail(1)
X = latest[features]

prediction = model.predict(X)[0]

col1, col2 = st.columns(2)

col1.metric("Current Price", f"{latest_price:.2f}")
col2.metric("Predicted Price", f"{prediction:.2f}")

if prediction > latest_price:
    st.success("Market trend: Upward")
else:
    st.error("Market trend: Downward")

# ---------------- DATA ----------------
st.subheader("Data Preview")
st.dataframe(filtered_df.tail(20))

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("""
### About Developer  
Daksh Vasani  
M.Sc Data Science  

This project demonstrates stock market analysis, technical indicators, and machine learning-based prediction using Python and Streamlit.
""")