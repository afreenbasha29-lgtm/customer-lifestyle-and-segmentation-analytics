# Customer Lifecycle & Segmentation Analytics

An end-to-end customer analytics project exploring purchasing behaviour, customer value, retention patterns, and revenue performance using Python and an interactive Streamlit dashboard.

**[Live Interactive Dashboard](https://customer-lifestyle-and-segmentation-analytics-fcadhqfkynpjudbi.streamlit.app/)**

## Project Overview

Understanding customer behaviour is essential for improving retention, identifying high-value customers, and making informed business decisions.

This project analyses historical online retail transactions to answer questions such as:

1. Which customer segments contribute the most revenue?
2. How concentrated is revenue among high-value customers?
3. How does customer purchasing activity change over time?
4. Which countries generate the most revenue?
5. How do customer cohorts behave after their first purchase?
6. Which customers may require retention-focused attention?

The analysis translates transaction-level data into actionable business insights through customer segmentation, cohort analysis, revenue analysis, and an interactive dashboard.

## Dataset

**Source:** [UCI Machine Learning Repository – Online Retail II](https://archive.ics.uci.edu/dataset/502/online%2Bretail%2Bii)

The dataset contains historical transactions from a UK-based online retailer between December 2009 and December 2011.

Key attributes include:
- Invoice number
- Product code and description
- Quantity
- Invoice date
- Unit price
- Customer ID
- Country

The original workbook contains two time-period sheets. The project consolidates these sheets and handles their overlapping dates to avoid double-counting records.

## Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Data visualization | Matplotlib, Plotly |
| Interactive dashboard | Streamlit |
| Development environment | Jupyter Notebook, VS Code |
| Version control | Git, GitHub |

## Analytical Workflow

### 1. Data Cleaning and Preparation
- Inspected missing values, duplicate records, and data types.
- Consolidated the two source sheets.
- Removed overlapping records between sheets.
- Identified and handled exact duplicate rows.
- Investigated missing customer and product descriptions.
- Classified cancellations, negative quantities, and unusual price records.
- Separated purchase-like transactions from other transaction types.

### 2. Exploratory Data Analysis
- Analysed revenue, orders, customers, and products.
- Examined repeat purchasing behaviour.
- Evaluated customer revenue concentration.
- Compared geographic market performance.
- Investigated monthly revenue and order trends.

### 3. RFM Customer Segmentation

Applied Recency, Frequency, and Monetary analysis to evaluate customer behaviour.

Customers were assigned to nine segments:

- Champions
- Loyal Customers
- Potential Loyalists
- At Risk
- Cannot Lose Them
- Hibernating
- Developing Customers
- Recent One-Time Customers
- Occasional One-Time Customers

### 4. Cohort Retention Analysis

Grouped customers by their first purchase month and examined subsequent monthly purchasing activity to understand cohort-level retention patterns.

### 5. Revenue and Geographic Analysis

Evaluated:
- Monthly revenue trends
- Average order value
- Revenue by customer segment
- Country-level revenue and customer performance
- Customer revenue concentration using the Herfindahl-Hirschman Index (HHI)

## Key Findings

The analysis produced the following findings:

| Metric | Result |
|---|---:|
| Identified customers | 5,878 |
| Countries analysed | 41 |
| Purchase invoices | 40,077 |
| Identified customer revenue | £17.37M |
| Average revenue per identified customer | £2,955.90 |
| Repeat customer rate | 72.39% |

**Customer segmentation**
- Champions represent 21.57% of identified customers but contribute 67.89% of identified customer revenue.
- Hibernating customers represent 27.88% of customers but contribute only 4.16% of revenue.
- These segments indicate different opportunities for customer engagement and retention.

**Geographic performance**
- The United Kingdom contributes 82.82% of identified customer revenue.
- International markets contribute the remaining 17.18%.
- Some international markets show high customer-level revenue concentration, requiring cautious interpretation.

**Revenue trends**
- November recorded the highest monthly revenue in both observed years.
- November 2011 revenue was approximately 0.88% lower than November 2010, despite an increase in orders.

## Dashboard Preview

### 1. Dashboard Overview
![Dashboard Overview](images/dashboard-overview.png)

### 2. Revenue Contribution by Customer Segment
![Segment Analysis](images/segment-analysis.png)

### 3. Customer Revenue Concentration
![Customer Concentration](images/customer-concentration.png)

### 4. Cohort Retention Analysis
![Cohort Retention](images/cohort-retention.png)

### 5. Individual Customer Lookup
![Customer Lookup](images/customer-lookup.png)


## Interactive Dashboard

The Streamlit dashboard provides:
- Business performance KPIs
- Customer segment revenue and distribution
- Country performance comparisons
- Customer revenue concentration analysis
- Individual customer lookup
- Customer comparison
- Cohort retention heatmap
- Customer segment filtering and CSV export

**[Explore the Live Dashboard](https://customer-lifestyle-and-segmentation-analytics-fcadhqfkynpjudbi.streamlit.app/)**

## Important Analytical Limitations

- Approximately 22.76% of consolidated, deduplicated records have missing Customer IDs. These transactions are excluded from customer-level segmentation but retained in the transaction data.
- Churn is not explicitly labelled in the dataset. Inactivity-based segments are analytical classifications, not confirmed churn predictions.
- Revenue represents historical gross purchase value, not profit.
- The dataset does not contain acquisition costs, operating costs, or profit margins, so predictive customer lifetime value is not calculated.
- December 2011 is a partial observation period.
- Exact duplicate removal and description recovery involve documented assumptions.

## Repository Structure

```text
customer-lifecycle-and-segmentation-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── dashboard/
│   └── app.py
│
├── reports/
├── images/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Running the Dashboard Locally

1. Clone the repository:

```bash
git clone https://github.com/afreenbasha29-lgtm/customer-lifestyle-and-segmentation-analytics.git
```

2. Navigate to the project directory:

```bash
cd customer-lifestyle-and-segmentation-analytics
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

4. Install the dependencies:

```bash
pip install -r requirements.txt
```

5. Run the dashboard:

```bash
python -m streamlit run dashboard/app.py
```

The processed CSV files must be available in `data/processed/` before launching the dashboard.

## Acknowledgement

Dataset: Chen, D. (2012). *Online Retail II*. UCI Machine Learning Repository.

[Dataset DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D)

Licensed under Creative Commons Attribution 4.0 (CC BY 4.0).

---

**Project Focus:** Customer Analytics | Business Intelligence | Customer Segmentation | Retention Analysis | Revenue Analytics
