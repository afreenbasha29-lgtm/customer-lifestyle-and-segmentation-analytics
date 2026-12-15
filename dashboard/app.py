import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Customer Analytics Dashboard",
    layout="wide"
)

# Project data directory
DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"

# Load datasets
rfm = pd.read_csv(DATA_DIR / "customer_rfm.csv")
monthly_revenue = pd.read_csv(DATA_DIR / "monthly_revenue.csv")
country = pd.read_csv(DATA_DIR / "country_performance.csv")
concentration = pd.read_csv(DATA_DIR / "country_concentration.csv")
cohort = pd.read_csv(DATA_DIR / "cohort_retention.csv")

# Dashboard heading
st.title("Customer Lifecycle & Segmentation Analytics")

st.write(
    "An interactive analysis of customer behaviour, "
    "purchasing patterns and revenue performance."
)

# Dataset verification
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{rfm['Customer ID'].nunique():,}")
col2.metric("Countries Analysed", f"{country['Country'].nunique():,}")
col3.metric("Customer Segments", f"{rfm['Customer_Segment'].nunique():,}")

st.success("All five datasets loaded successfully.")

# Business Performance
st.subheader("Business Performance")

total_revenue = rfm["Monetary"].sum()

average_customer_revenue = rfm["Monetary"].mean()

repeat_customers = (rfm["Frequency"] > 1).sum()

repeat_customer_rate = (
    repeat_customers / len(rfm)
) * 100

col1, col2, col3 = st.columns(3)

col1.metric(
    "Identified Customer Revenue",
    f"£{total_revenue:,.0f}"
)

col2.metric(
    "Average Revenue per Customer",
    f"£{average_customer_revenue:,.2f}"
)

col3.metric(
    "Repeat Customer Rate",
    f"{repeat_customer_rate:.2f}%"
)

# Customer Segment Analysis
st.subheader("Revenue Contribution by Customer Segment")

segment_revenue = (
    rfm.groupby("Customer_Segment")
    .agg(
        Revenue=("Monetary", "sum"),
        Customers=("Customer ID", "nunique")
    )
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

fig = px.bar(
    segment_revenue.sort_values("Revenue"),
    x="Revenue",
    y="Customer_Segment",
    orientation="h",
    color="Revenue",
    color_continuous_scale="Blues",
    title="Revenue Contribution by Customer Segment",
    labels={
        "Revenue": "Revenue (£)",
        "Customer_Segment": "Customer Segment"
    },
    hover_data=["Customers"]
)

fig.update_layout(
    yaxis_title="",
    xaxis_title="Revenue (£)",
    coloraxis_showscale=False
)

st.plotly_chart(fig, use_container_width=True)

# Customer Distribution by Segment
st.subheader("Customer Distribution by Segment")

segment_customers = (
    rfm.groupby("Customer_Segment")
    .agg(Customers=("Customer ID", "nunique"))
    .reset_index()
    .sort_values("Customers", ascending=True)
)

fig = px.bar(
    segment_customers,
    x="Customers",
    y="Customer_Segment",
    orientation="h",
    text="Customers",
    labels={
        "Customers": "Number of Customers",
        "Customer_Segment": "Customer Segment"
    }
)

fig.update_traces(textposition="outside")

fig.update_layout(
    yaxis_title="",
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

# Geographic Revenue Analysis
st.subheader("Revenue by Country")

top_countries = (
    country.nlargest(10, "Total_Revenue")
    .sort_values("Total_Revenue")
)

fig = px.bar(
    top_countries,
    x="Total_Revenue",
    y="Country",
    orientation="h",
    color="Total_Revenue",
    color_continuous_scale="Blues",
    hover_data=["Unique_Customers", "Total_Orders"],
    labels={
        "Total_Revenue": "Revenue (£)",
        "Country": "Country",
        "Unique_Customers": "Customers",
        "Total_Orders": "Orders"
    }
)

fig.update_layout(
    yaxis_title="",
    coloraxis_showscale=False
)

st.plotly_chart(fig, use_container_width=True)

# International Market Comparison (Excluding UK)

international = country[
    country["Country"] != "United Kingdom"
].nlargest(10, "Total_Revenue")

international = international.sort_values("Total_Revenue")

st.subheader("Top 10 International Markets")

fig = px.bar(
    international,
    x="Total_Revenue",
    y="Country",
    orientation="h",
    color="Total_Revenue",
    color_continuous_scale="Blues",
    hover_data=["Unique_Customers", "Total_Orders"],
    labels={
        "Total_Revenue": "Revenue (£)",
        "Country": "Country",
        "Unique_Customers": "Customers",
        "Total_Orders": "Orders"
    }
)

fig.update_layout(
    yaxis_title="",
    coloraxis_showscale=False
)

st.plotly_chart(fig, use_container_width=True)

# Customer Revenue Concentration
st.subheader("Customer Revenue Concentration by Country")

concentration_top = (
    concentration
    .nlargest(10, "Total_Revenue")
    .sort_values("HHI_10000")
)

fig = px.bar(
    concentration_top,
    x="HHI_10000",
    y="Country",
    orientation="h",
    color="HHI_10000",
    color_continuous_scale="Reds",
    hover_data=["Total_Revenue", "Unique_Customers"],
    labels={
        "HHI_10000": "Customer Concentration (HHI)",
        "Country": "Country",
        "Total_Revenue": "Revenue (£)",
        "Unique_Customers": "Customers"
    }
)

fig.update_traces(
    text=concentration_top["HHI_10000"].round(0).astype(int),
    textposition="outside"
)

fig.update_layout(
    xaxis_title="HHI (0–10,000)",
    yaxis_title="",
    coloraxis_showscale=False
)

st.plotly_chart(fig, use_container_width=True)

# Monthly Revenue Trend
st.subheader("Monthly Revenue Trend")

monthly_revenue["InvoiceMonth"] = pd.to_datetime(
    monthly_revenue["InvoiceMonth"].astype(str)
)

monthly_revenue = monthly_revenue.sort_values("InvoiceMonth")

fig = px.line(
    monthly_revenue,
    x="InvoiceMonth",
    y="Total_Revenue",
    markers=True,
    labels={
        "InvoiceMonth": "Month",
        "Total_Revenue": "Revenue (£)"
    }
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# Monthly Order Volume
st.subheader("Monthly Order Volume")

fig = px.bar(
    monthly_revenue,
    x="InvoiceMonth",
    y="Total_Orders",
    labels={
        "InvoiceMonth": "Month",
        "Total_Orders": "Number of Orders"
    },
    color="Total_Orders",
    color_continuous_scale="Blues"
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Number of Orders",
    coloraxis_showscale=False
)

st.plotly_chart(fig, use_container_width=True)

# Monthly Average Order Value
st.subheader("Monthly Average Order Value")

fig = px.line(
    monthly_revenue,
    x="InvoiceMonth",
    y="Average_Order_Value",
    markers=True,
    labels={
        "InvoiceMonth": "Month",
        "Average_Order_Value": "Average Order Value (£)"
    }
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Average Order Value (£)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# Monthly Performance Comparison
st.subheader("Monthly Business Performance")

metric_choice = st.selectbox(
    "Select a metric",
    [
        "Total Revenue",
        "Total Orders",
        "Average Order Value"
    ]
)

metric_config = {
    "Total Revenue": {
        "column": "Total_Revenue",
        "axis": "Revenue (£)"
    },
    "Total Orders": {
        "column": "Total_Orders",
        "axis": "Number of Orders"
    },
    "Average Order Value": {
        "column": "Average_Order_Value",
        "axis": "Average Order Value (£)"
    }
}

selected_metric = metric_config[metric_choice]

fig = px.line(
    monthly_revenue,
    x="InvoiceMonth",
    y=selected_metric["column"],
    markers=True,
    labels={
        "InvoiceMonth": "Month",
        selected_metric["column"]: selected_metric["axis"]
    },
    title=f"Monthly {metric_choice} Trend"
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title=selected_metric["axis"],
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# RFM Customer Segmentation
st.header("Customer Segmentation Analysis")

st.write(
    "Explore customer behaviour using Recency, Frequency and Monetary analysis."
)

# Segment filter
selected_segment = st.selectbox(
    "Select Customer Segment",
    ["All Segments"] + sorted(rfm["Customer_Segment"].unique().tolist())
)

# Filter customers
if selected_segment == "All Segments":
    filtered_rfm = rfm.copy()
else:
    filtered_rfm = rfm[
        rfm["Customer_Segment"] == selected_segment
    ].copy()

# Segment KPIs
col1, col2, col3 = st.columns(3)

col1.metric(
    "Customers",
    f"{len(filtered_rfm):,}"
)

col2.metric(
    "Average Recency",
    f"{filtered_rfm['Recency'].mean():.0f} days"
)

col3.metric(
    "Average Customer Spending",
    f"£{filtered_rfm['Monetary'].mean():,.2f}"
)

# Customer Segment Distribution
st.subheader("Customer Segment Distribution")

segment_distribution = (
    filtered_rfm["Customer_Segment"]
    .value_counts()
    .reset_index()
)

segment_distribution.columns = [
    "Customer_Segment",
    "Customers"
]

fig = px.pie(
    segment_distribution,
    names="Customer_Segment",
    values="Customers",
    hole=0.45,
    title="Customer Distribution Across Segments"
)

fig.update_traces(
    textposition="inside",
    textinfo="percent"
)

st.plotly_chart(fig, use_container_width=True)

# Customer Comparison
st.subheader("Compare Two Customers")

col1, col2 = st.columns(2)

with col1:
    customer_1 = st.number_input(
        "First Customer ID",
        min_value=0,
        value=18102,
        step=1,
        key="customer_1"
    )

with col2:
    customer_2 = st.number_input(
        "Second Customer ID",
        min_value=0,
        value=14646,
        step=1,
        key="customer_2"
    )

if customer_1 == customer_2:
    st.warning("Please enter two different Customer IDs.")

else:
    comparison = rfm.set_index("Customer ID")

    if customer_1 in comparison.index and customer_2 in comparison.index:

        comparison = comparison.loc[
            [customer_1, customer_2],
            [
                "Recency",
                "Frequency",
                "Monetary",
                "RFM_Score",
                "Customer_Segment"
            ]
        ]

        comparison.columns = comparison.columns.astype(str)

        st.dataframe(
            comparison.T,
            use_container_width=True
        )

    else:
        st.warning("One or both Customer IDs were not found.")
# Individual Customer Lookup
st.subheader("Individual Customer Lookup")

customer_id = st.number_input(
    "Enter Customer ID",
    min_value=0,
    step=1,
    value=18102
)

customer_record = rfm[
    rfm["Customer ID"] == customer_id
]

if not customer_record.empty:

    customer = customer_record.iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Recency", f"{customer['Recency']} days")
    col2.metric("Frequency", int(customer["Frequency"]))
    col3.metric("Monetary", f"£{customer['Monetary']:,.2f}")
    col4.metric("RFM Score", customer["RFM_Score"])

    st.info(
        f"Customer Segment: {customer['Customer_Segment']}"
    )

else:
    st.warning("Customer ID not found.")
# Customer details
st.subheader("Customer Details")

st.dataframe(
    filtered_rfm[
        [
            "Customer ID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Customer_Segment"
        ]
    ].sort_values("Monetary", ascending=False),
    use_container_width=True,
    hide_index=True
)
# Download filtered customer data
csv_data = filtered_rfm.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Data (CSV)",
    data=csv_data,
    file_name="customer_segment_data.csv",
    mime="text/csv"
)
# Cohort Retention Analysis
st.header("Cohort Retention Analysis")

st.write(
    "Track the percentage of customers who make purchases "
    "in subsequent months after their first purchase."
)

# Prepare cohort data
cohort_display = cohort.copy()

# Use the first column as the cohort index
cohort_display = cohort_display.set_index(
    cohort_display.columns[0]
)

cohort_display.index = cohort_display.index.astype(str)
cohort_display.columns = cohort_display.columns.astype(str)

# Create heatmap
fig = px.imshow(
    cohort_display,
    labels={
        "x": "Months Since First Purchase",
        "y": "Customer Acquisition Cohort",
        "color": "Retention (%)"
    },
    title="Monthly Customer Retention Heatmap",
    color_continuous_scale="Blues",
    aspect="auto",
    text_auto=".False"
)

fig.update_layout(height=750)

st.plotly_chart(fig, use_container_width=True)

# Country Performance Analysis
st.header("Country Performance Analysis")

st.write(
    "Explore revenue, customer activity and order performance "
    "across different countries."
)

# Country selector
selected_country = st.selectbox(
    "Select a Country",
    sorted(country["Country"].unique())
)

# Filter selected country
country_record = country[
    country["Country"] == selected_country
].iloc[0]

# Display country KPIs
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Revenue",
    f"£{country_record['Total_Revenue']:,.2f}"
)

col2.metric(
    "Unique Customers",
    f"{int(country_record['Unique_Customers']):,}"
)

col3.metric(
    "Total Orders",
    f"{int(country_record['Total_Orders']):,}"
)

col1, col2 = st.columns(2)

col1.metric(
    "Average Order Value",
    f"£{country_record['Average_Order_Value']:,.2f}"
)

col2.metric(
    "Revenue per Customer",
    f"£{country_record['Revenue_Per_Customer']:,.2f}"
)

# Top 10 Countries by Revenue
st.subheader("Top 10 Countries by Revenue")

top_countries = country.nlargest(
    10,
    "Total_Revenue"
).sort_values("Total_Revenue")

fig = px.bar(
    top_countries,
    x="Total_Revenue",
    y="Country",
    orientation="h",
    title="Top 10 Countries by Customer Revenue",
    labels={
        "Total_Revenue": "Revenue (£)",
        "Country": "Country"
    },
    text_auto=".2s"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Customer Revenue Concentration Analysis
st.header("Customer Revenue Concentration Analysis")

st.write(
    "Measure how concentrated customer revenue is within each country "
    "using the Herfindahl-Hirschman Index (HHI)."
)

# Select the 10 largest countries by revenue
top_concentration = (
    concentration.nlargest(10, "Total_Revenue")
    .sort_values("HHI_10000")
)

fig = px.bar(
    top_concentration,
    x="HHI_10000",
    y="Country",
    orientation="h",
    text="HHI_10000",
    title="Customer Revenue Concentration by Country",
    labels={
        "HHI_10000": "Customer Concentration Index (0–10,000)",
        "Country": "Country"
    }
)

fig.update_traces(
    texttemplate="%{text:.0f}",
    textposition="outside"
)

st.plotly_chart(fig, use_container_width=True)

# Country concentration lookup
selected_market = st.selectbox(
    "Investigate Customer Concentration",
    sorted(concentration["Country"].unique()),
    key="concentration_country"
)

market_data = concentration[
    concentration["Country"] == selected_market
].iloc[0]

col1, col2, col3 = st.columns(3)

col1.metric(
    "HHI",
    f"{market_data['HHI_10000']:,.2f}"
)

col2.metric(
    "Unique Customers",
    f"{int(market_data['Unique_Customers']):,}"
)

col3.metric(
    "Total Revenue",
    f"£{market_data['Total_Revenue']:,.2f}"
)

# Executive Insights
st.header("Executive Insights & Recommendations")

st.subheader("1. Customer Segmentation")

st.markdown("""
- Champions represent 21.57% of identified customers but generate
  67.89% of identified customer revenue.
- Hibernating customers represent 27.88% of customers but contribute
  only 4.16% of revenue.
- The business should protect high-value customers while investigating
  whether targeted reactivation campaigns can recover inactive customers.
""")

st.divider()

st.subheader("2. Geographic Performance")

st.markdown("""
- The United Kingdom contributes 82.82% of identified customer revenue.
- International markets contribute 17.18%.
- Some international markets show high customer revenue concentration.
- The business should evaluate opportunities to diversify international
  revenue and reduce dependence on a small number of large customers.
""")

st.divider()

st.subheader("3. Customer Retention")

st.markdown("""
- Cohort retention generally declines as more months pass after
  customer acquisition.
- Some customers return after skipping one or more months.
- The business should investigate repeat-purchase patterns and
  test targeted retention campaigns.
""")

st.divider()

st.subheader("4. Revenue Performance")

st.markdown("""
- November was the highest-revenue month in both observed years.
- November 2011 revenue was approximately 0.88% lower than November 2010.
- Orders increased while average order value declined.
- The business should investigate changes in basket size and product mix.
""")

st.divider()

st.subheader("Important Analytical Limitations")

st.markdown("""
- Customer-level analysis excludes transactions without Customer IDs.
- Revenue represents historical gross purchase value, not profit.
- Churn is not directly labelled in the dataset.
- The dataset ends on 9 December 2011, making December 2011 incomplete.
- Historical customer behaviour does not guarantee future purchasing behaviour.
""")