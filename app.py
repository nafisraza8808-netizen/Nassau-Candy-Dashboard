
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    page_icon="🍫",
    layout="wide"
)

# Title
st.title("🍫 Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Performance Analysis")

# Load Dataset
df = pd.read_csv("Nassau Candy Distributor(1).csv")

# Convert Order Date
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="mixed",
    dayfirst=True
)

st.success("Dataset Loaded Successfully!")

# Dataset Preview
with st.expander("View Dataset Preview"):
    st.dataframe(df.head())
    st.write("Dataset Shape:", df.shape)

# --------------------------------
# INTERACTIVE FILTERS
# --------------------------------

st.sidebar.header("Dashboard Filters")

regions = sorted(df["Region"].dropna().unique())
divisions = sorted(df["Division"].dropna().unique())
products = sorted(df["Product Name"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    divisions,
    default=divisions
)

selected_products = st.sidebar.multiselect(
    "Select Product",
    products,
    default=products
)

# Apply Filters
filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Division"].isin(selected_divisions)) &
    (df["Product Name"].isin(selected_products))
].copy()

st.sidebar.write("Filtered Records:", len(filtered_df))

# --------------------------------
# KPI CALCULATIONS
# --------------------------------

if filtered_df.empty:
    st.warning("No data available. Please change your filters.")

else:
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Gross Profit"].sum()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    total_orders = filtered_df["Order ID"].nunique()

    # KPI Dashboard
    st.subheader("Business Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Gross Profit", f"${total_profit:,.2f}")
    col3.metric("Profit Margin", f"{profit_margin:.2f}%")
    col4.metric("Total Orders", f"{total_orders:,}")

    # --------------------------------
    # TOP 10 PRODUCTS BY SALES
    # --------------------------------

    st.subheader("Top 10 Products by Sales")

    product_sales = (
        filtered_df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig1 = px.bar(
        product_sales,
        x="Sales",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Sales",
        text_auto=".2s"
    )

    fig1.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig1, use_container_width=True)

    # --------------------------------
    # REGION-WISE SALES
    # --------------------------------

    st.subheader("Region-wise Sales Performance")

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Sales Distribution by Region",
        hole=0.4
    )

    st.plotly_chart(fig2, use_container_width=True)

    # --------------------------------
    # DIVISION-WISE GROSS PROFIT
    # --------------------------------

    st.subheader("Division-wise Gross Profit")

    division_profit = (
        filtered_df.groupby("Division")["Gross Profit"]
        .sum()
        .reset_index()
        .sort_values("Gross Profit", ascending=False)
    )

    fig3 = px.bar(
        division_profit,
        x="Division",
        y="Gross Profit",
        title="Gross Profit by Division",
        text_auto=".2s"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # --------------------------------
    # MONTHLY SALES TREND
    # --------------------------------

    st.subheader("Monthly Sales Trend")

    monthly_data = filtered_df.copy()

    monthly_data["Month"] = (
        monthly_data["Order Date"].dt.strftime("%Y-%m")
    )

    monthly_sales = (
        monthly_data.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    fig4 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # --------------------------------
    # TOP 10 PRODUCTS BY PROFIT MARGIN
    # --------------------------------

    st.subheader("Top 10 Products by Profit Margin")

    product_margin = (
        filtered_df.groupby("Product Name")[["Sales", "Gross Profit"]]
        .sum()
        .reset_index()
    )

    product_margin = product_margin[
        product_margin["Sales"] != 0
    ].copy()

    product_margin["Profit Margin"] = (
        product_margin["Gross Profit"] /
        product_margin["Sales"]
    ) * 100

    product_margin = product_margin.sort_values(
        "Profit Margin", ascending=False
    ).head(10)

    fig5 = px.bar(
        product_margin,
        x="Profit Margin",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Profit Margin",
        text_auto=".2f"
    )

    fig5.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Profit Margin (%)"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # --------------------------------
    # SALES VS GROSS PROFIT
    # --------------------------------

    st.subheader("Sales vs Gross Profit Analysis")

    product_performance = (
        filtered_df.groupby("Product Name")[["Sales", "Gross Profit"]]
        .sum()
        .reset_index()
    )

    fig6 = px.scatter(
        product_performance,
        x="Sales",
        y="Gross Profit",
        hover_name="Product Name",
        title="Product Sales vs Gross Profit",
        labels={
            "Sales": "Total Sales ($)",
            "Gross Profit": "Gross Profit ($)"
        }
    )

    st.plotly_chart(fig6, use_container_width=True)

    # --------------------------------
    # FILTERED DATA TABLE
    # --------------------------------

    st.subheader("Filtered Data Details")
    st.dataframe(filtered_df, use_container_width=True)

    st.caption(
        "Nassau Candy Distributor | Profitability & Margin Analysis"
    )
