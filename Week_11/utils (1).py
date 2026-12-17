from pathlib import Path
import pandas as pd
import streamlit as st

DATA_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "superstore.csv"
)

STATE_CODES = {
    "Alabama": "AL",
    "Arizona": "AZ",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Florida": "FL",
    "Georgia": "GA",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Jersey": "NJ",
    "New York": "NY",
    "North Carolina": "NC",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "South Carolina": "SC",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Virginia": "VA",
    "Washington": "WA",
    "Wisconsin": "WI"
}


@st.cache_data
def load_data():
    df = pd.read_csv(
        DATA_PATH,
        encoding="latin1",
        encoding_errors="replace"
    )

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    df["order_date"] = pd.to_datetime(df["order_date"])

    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    df["state_code"] = df["state"].map(STATE_CODES)

    return df


def kpis(df):
    sales = df["sales"].sum()
    profit = df["profit"].sum()
    orders = df["order_id"].nunique()

    margin = profit / sales if sales else 0

    return sales, profit, margin, orders
