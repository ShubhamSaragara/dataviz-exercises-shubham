import streamlit as st
import plotly.express as px

from utils import load_data, kpis

st.title("📊 Superstore Analytics")
st.caption("Business Performance | Sales Overview")

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = ["All"] + sorted(df["region"].unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

categories = ["All"] + sorted(df["category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["region"] == selected_region]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]

# KPI cards
sales, profit, margin, orders = kpis(filtered_df)

st.markdown("### 📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"${sales:,.0f}")
col2.metric("📈 Total Profit", f"${profit:,.0f}")
col3.metric("🎯 Profit Margin", f"{margin:.1%}")
col4.metric("🛒 Total Orders", f"{orders:,}")

st.divider()

# Tabs
tab1, tab2, tab3 = st.tabs(
    ["📅 Sales Trends", "👥 Customer Segments", "🌎 Regional Performance"]
)

# Sales trends
with tab1:
    st.subheader("Monthly Sales Performance")

    monthly = (
        filtered_df.groupby("order_month")["sales"]
        .sum()
        .reset_index()
    )

    fig = px.area(
        monthly,
        x="order_month",
        y="sales",
        markers=True,
        color_discrete_sequence=["#2563EB"],
        title="Monthly Sales Trend"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Month",
        yaxis_title="Sales ($)",
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

# Customer segments
with tab2:
    st.subheader("Sales by Customer Segment")

    segment = (
        filtered_df.groupby("segment")["sales"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        segment,
        names="segment",
        values="sales",
        hole=0.5,
        color_discrete_sequence=["#2563EB", "#0EA5E9", "#F59E0B"],
        title="Customer Segment Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# Regional performance
with tab3:
    st.subheader("Profit by Region")

    region_data = (
        filtered_df.groupby("region")["profit"]
        .sum()
        .reset_index()
        .sort_values("profit")
    )

    fig = px.bar(
        region_data,
        x="profit",
        y="region",
        orientation="h",
        color="profit",
        color_continuous_scale="Blues",
        title="Regional Profit Comparison"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)
