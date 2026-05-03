st.set_page_config(page_title="Complaint Dashboard", layout="wide")
import streamlit as st
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("Complaint Dashboard")

df = pd.read_json(f"{API_URL}/complaints")
summary = pd.read_json(f"{API_URL}/summary", typ="series")

col1, col2, col3 = st.columns(3)
col1.metric("Total", summary["total_complaints"])
col2.metric("Closed", summary["closed_complaints"])
col3.metric("Avg Time", summary["avg_closure_time"])

st.dataframe(df)