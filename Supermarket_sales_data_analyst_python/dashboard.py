
import pandas as pd
import streamlit as st
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Superstore Dashboard",
    layout="wide"
)

# Chart styling
chart_template = "plotly_white"

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/Superstore_cleaned.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df

df = load_data()

# Dashboard title
st.title("Superstore Sales & Profitability")
st.caption("Business Performance Analysis")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = sorted(df["Order Date"].dt.year.unique())
selected_year = st.sidebar.selectbox(
    "Year",
    ["All Years"] + years
)

regions = sorted(df["Region"].unique())
selected_region = st.sidebar.selectbox(
    "Region",
    ["All Regions"] + regions
)

categories = sorted(df["Category"].unique())
selected_category = st.sidebar.selectbox(
    "Category",
    ["All Categories"] + categories
)

segments = sorted(df["Segment"].unique())
selected_segment = st.sidebar.selectbox(
    "Customer Segment",
    ["All Segments"] + segments
)

# Apply filters
filtered_df = df.copy()

if selected_year != "All Years":
    filtered_df = filtered_df[filtered_df["Order Date"].dt.year == selected_year]

if selected_region != "All Regions":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]

if selected_category != "All Categories":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

if selected_segment != "All Segments":
    filtered_df = filtered_df[filtered_df["Segment"] == selected_segment]

# Calculate key metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()

if total_sales != 0:
    profit_margin = total_profit / total_sales * 100
else:
    profit_margin = 0

if filtered_df.empty:
    st.warning("No data available for the selected filters. Please adjust your selection.")
    st.stop()

# Display KPI metrics
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")


# Monthly sales and profit
st.subheader("Sales and Profit Trends")

monthly_performance = (filtered_df.set_index("Order Date").resample("ME")[["Sales", "Profit"]].sum().reset_index())

# Create two columns for the charts
col1, col2 = st.columns(2)

with col1:
    sales_chart = px.line(
        monthly_performance,
        x="Order Date",
        y="Sales",
        title="Monthly Sales",
        markers=True,
        template=chart_template
    )

    sales_chart.update_layout(
        xaxis_title="Month",
        yaxis_title="Sales"
    )

    st.plotly_chart(sales_chart, width="stretch")

with col2:
    profit_chart = px.line(
        monthly_performance,
        x="Order Date",
        y="Profit",
        title="Monthly Profit",
        markers=True,
        template=chart_template
    )

    profit_chart.update_layout(
        xaxis_title="Month",
        yaxis_title="Profit"
    )

    st.plotly_chart(profit_chart, width="stretch")


# Sales and profit margin by category
st.subheader("Category Performance")

category_performance = filtered_df.groupby("Category")[["Sales", "Profit"]].sum()

category_performance["Profit Margin %"] = (category_performance["Profit"] / category_performance["Sales"] * 100)

category_performance = category_performance.sort_values("Sales", ascending=False)

col1, col2 = st.columns(2)

with col1:
    sales_chart = px.bar(
        category_performance.reset_index(),
        x="Category",
        y="Sales",
        title="Sales by Category",
        text_auto=".2s",
        template=chart_template
    )

    sales_chart.update_layout(yaxis_title="Sales", xaxis_title="")
    st.plotly_chart(sales_chart, width="stretch")

with col2:
    margin_chart = px.bar(
        category_performance.reset_index(),
        x="Category",
        y="Profit Margin %",
        title="Profit Margin by Category",
        text_auto=".2f",
        template=chart_template
    )

    margin_chart.update_layout(yaxis_title="Profit Margin %", xaxis_title="")
    st.plotly_chart(margin_chart, width="stretch")

lowest_margin_category = category_performance["Profit Margin %"].idxmin()

st.info(f"{lowest_margin_category} has the lowest profit margin among the selected product categories")


# Sales and profit margin by region
st.subheader("Regional Performance")

region_performance = filtered_df.groupby("Region")[["Sales", "Profit"]].sum()

region_performance["Profit Margin %"] = (region_performance["Profit"] / region_performance["Sales"] * 100)

region_performance = region_performance.sort_values("Sales", ascending=False)

col1, col2 = st.columns(2)

with col1:
    sales_chart = px.bar(
        region_performance.reset_index(),
        x="Region",
        y="Sales",
        title="Sales by Region",
        text_auto=".2s",
        template=chart_template
    )

    sales_chart.update_layout(yaxis_title="Sales", xaxis_title="")
    st.plotly_chart(sales_chart, width="stretch")

with col2:
    margin_chart = px.bar(
        region_performance.reset_index(),
        x="Region",
        y="Profit Margin %",
        title="Profit Margin by Region",
        text_auto=".2f",
        template=chart_template
    )

    margin_chart.update_layout(yaxis_title="Profit Margin %", xaxis_title="")
    st.plotly_chart(margin_chart, width="stretch")

# Highlight regional performance
best_sales_region = region_performance["Sales"].idxmax()
lowest_margin_region = region_performance["Profit Margin %"].idxmin()

st.info(f"{best_sales_region} generates the highest sales, while {lowest_margin_region} has the lowest profit margin")

# Sales and profit margin by customer segment
st.subheader("Customer Segment Performance")

segment_performance = filtered_df.groupby("Segment")[["Sales", "Profit"]].sum()

segment_performance["Profit Margin %"] = (segment_performance["Profit"] / segment_performance["Sales"] * 100)

segment_performance = segment_performance.sort_values("Sales", ascending=False)

col1, col2 = st.columns(2)

with col1:
    sales_chart = px.bar(
        segment_performance.reset_index(),
        x="Segment",
        y="Sales",
        title="Sales by Customer Segment",
        text_auto=".2s",
        template=chart_template
    )

    sales_chart.update_layout(yaxis_title="Sales", xaxis_title="")
    st.plotly_chart(sales_chart, width="stretch")

with col2:
    margin_chart = px.bar(
        segment_performance.reset_index(),
        x="Segment",
        y="Profit Margin %",
        title="Profit Margin by Customer Segment",
        text_auto=".2f",
        template=chart_template
    )

    margin_chart.update_layout(yaxis_title="Profit Margin %", xaxis_title="")
    st.plotly_chart(margin_chart, width="stretch")

best_margin_segment = segment_performance["Profit Margin %"].idxmax()

st.info(
    f"{best_margin_segment} has the highest profit margin among the selected customer segments")

# Profitability by discount level
st.subheader("Discount Analysis")

discount_performance = filtered_df.groupby("Discount")[["Sales", "Profit"]].sum()

discount_performance["Profit Margin %"] = (
    discount_performance["Profit"] / discount_performance["Sales"] * 100
)

discount_performance = discount_performance.reset_index()
discount_performance["Discount"] = discount_performance["Discount"] * 100

col1, col2 = st.columns(2)

with col1:
    profit_chart = px.bar(
        discount_performance,
        x="Discount",
        y="Profit",
        title="Profit by Discount Level",
        text_auto=".2s",
        template=chart_template
    )

    profit_chart.update_layout(
        xaxis_title="Discount",
        yaxis_title="Profit"
    )

    st.plotly_chart(profit_chart, width="stretch")

with col2:
    margin_chart = px.bar(
        discount_performance,
        x="Discount",
        y="Profit Margin %",
        title="Profit Margin by Discount Level",
        text_auto=".2f",
        template=chart_template
    )

    margin_chart.update_layout(
        xaxis_title="Discount",
        yaxis_title="Profit Margin %"
    )

    st.plotly_chart(margin_chart, width="stretch")

loss_discounts = discount_performance.loc[discount_performance["Profit"] < 0, "Discount"]

if not loss_discounts.empty:
    first_loss_discount = loss_discounts.min()

    st.info(f"The first discount level with negative total profit in the selected data is {first_loss_discount:.0f}%")


# Business Insights
st.subheader("Business Insights")

best_profit_category = category_performance["Profit"].idxmax()
best_profit_region = region_performance["Profit"].idxmax()
best_margin_segment = segment_performance["Profit Margin %"].idxmax()

st.markdown(f"**{best_profit_category}** generates the highest profit among product categories")

st.markdown(f"**{best_profit_region}** generates the highest profit among regions")

st.markdown(f"**{best_margin_segment}** has the highest profit margin among customer segments")

st.caption("Insights are based on the currently selected dashboard filters")