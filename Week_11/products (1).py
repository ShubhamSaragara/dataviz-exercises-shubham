
import streamlit as st
import plotly.express as px

from utils import load_data

st.title("Superstore Diagnose")

df = load_data()

st.subheader("Profit and Loss by Sub-Category")

subcategory = (
    df.groupby("sub_category")["profit"]
    .sum()
    .reset_index()
    .sort_values("profit")
)

fig = px.bar(
    subcategory,
    x="profit",
    y="sub_category",
    orientation="h",
    color="profit",
    color_continuous_scale="RdYlGn",
    title="Profit by Sub-Category"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Profit by Category and Region")

category_region = (
    df.groupby(["category", "region"])["profit"]
    .sum()
    .reset_index()
)

fig = px.bar(
    category_region,
    x="category",
    y="profit",
    color="region",
    barmode="group",
    title="Category Profit Across Regions"
)

st.plotly_chart(fig, use_container_width=True)
