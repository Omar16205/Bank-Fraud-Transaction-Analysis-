import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fraud Detection Dashboard", layout="wide")
st.title("🏦 Banking Anomaly Detection Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv('flagged_transactions.csv')

df = load_data()

st.sidebar.header("Investigation Filters")

min_score = float(df['Anomaly_Score'].min())
max_score = float(df['Anomaly_Score'].max())

score_filter = st.sidebar.slider(
    "Maximum Anomaly Score", 
    min_value=min_score, 
    max_value=max_score, 
    value=-0.05, 
    step=0.01
)

night_only = st.sidebar.checkbox("Show Only Night Transactions")

filtered_df = df[df['Anomaly_Score'] <= score_filter]

if night_only:
    filtered_df = filtered_df[filtered_df['IsNightTransaction'] == 1]

st.metric("Total Suspicious Transactions Flagged", len(filtered_df))

st.subheader("Flagged Transactions Database")
st.dataframe(filtered_df, use_container_width=True)

st.subheader("Amount vs Balance Analysis")
st.scatter_chart(
    data=filtered_df, 
    x='AccountBalance', 
    y='TransactionAmount',
    color='#e74c3c'
)