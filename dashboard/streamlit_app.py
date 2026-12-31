import os

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine


st.set_page_config(page_title="Fraud Detection Dashboard", layout="wide")
st.title("Fraud Detection Dashboard")


def get_database_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        st.error("DATABASE_URL is not configured. Add it to the dashboard environment.")
        st.stop()

    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg2://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg2://", 1)
    return url


@st.cache_resource
def get_engine():
    return create_engine(get_database_url(), pool_pre_ping=True)


@st.cache_data(ttl=60)
def load_transactions():
    return pd.read_sql(
        "SELECT * FROM transactions ORDER BY id DESC",
        get_engine(),
    )


try:
    df = load_transactions()
except Exception as exc:
    st.error("Unable to load transactions from the configured database.")
    st.exception(exc)
    st.stop()

if df.empty:
    st.info("No transactions have been recorded yet.")
    st.stop()

df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
total_transactions = len(df)
total_fraud = int(df["is_fraud"].fillna(False).sum())
average_probability = float(df["probability"].mean())

col1, col2, col3 = st.columns(3)
col1.metric("Total transactions", total_transactions)
col2.metric("Flagged as fraud", total_fraud)
col3.metric("Average fraud probability", f"{average_probability:.2%}")

st.subheader("Latest transactions")
st.dataframe(df.head(20), use_container_width=True)

st.subheader("Fraud probability over time")
timeline = df.dropna(subset=["created_at"]).sort_values("created_at")
if not timeline.empty:
    fig = px.line(
        timeline,
        x="created_at",
        y="probability",
        color="is_fraud",
        labels={"is_fraud": "Flagged as fraud", "probability": "Fraud probability"},
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No valid transaction timestamps are available for the timeline.")

st.subheader("Filter by fraud probability")
threshold = st.slider("Minimum probability", 0.0, 1.0, 0.5, 0.01)
filtered = df[df["probability"] >= threshold]
st.dataframe(filtered, use_container_width=True)
