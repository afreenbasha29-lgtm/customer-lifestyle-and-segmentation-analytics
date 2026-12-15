# Customer Lifecycle and Segmentation Analytics

## Project Overview

This project analyses historical online retail transactions to understand customer purchasing behaviour, identify valuable customer segments, evaluate customer retention and examine revenue performance.

The objective is to convert raw transactional data into actionable business insights using Python, SQL-oriented analytical thinking, customer segmentation techniques and interactive visualisation.

## Business Objectives

- Identify high-value and repeat customers using RFM analysis.
- Segment customers based on purchasing behaviour.
- Evaluate customer retention using cohort analysis.
- Analyse revenue trends across time, products and countries.
- Measure customer revenue concentration.
- Develop actionable recommendations for customer engagement and retention.

## Dataset

**Source:** UCI Machine Learning Repository — Online Retail II.

The dataset contains historical transactions from December 2009 to December 2011.

Key fields include:
- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

The business scenario is hypothetical and is used to demonstrate retail customer analytics.

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Analytical Methodology

1. Data exploration and quality assessment.
2. Dataset consolidation and duplicate investigation.
3. Missing-value analysis and selected description recovery.
4. Transaction classification and revenue calculation.
5. Customer-level KPI analysis.
6. RFM scoring and customer segmentation.
7. Cohort-based retention analysis.
8. Revenue, product and country performance analysis.
9. Customer revenue concentration analysis.
10. Interactive dashboard development.

## Key Findings

- Analysed 5,878 identified customers.
- Identified customer purchase revenue was approximately £17.37 million.
- Repeat customer rate was 72.39%.
- Champions represented 21.57% of customers and contributed 67.89% of identified customer revenue.
- The UK contributed 82.82% of identified customer revenue.
- International markets showed varying levels of customer revenue concentration.

## Dashboard

The Streamlit dashboard provides interactive views of:

- Customer segmentation
- RFM customer analysis
- Customer comparisons
- Cohort retention
- Monthly revenue trends
- Country performance
- Customer revenue concentration

## Important Data Limitations

- Customer IDs are missing for a portion of transactions. These transactions are excluded from customer-level analysis.
- Churn is not directly labelled. Inactivity-based segments are analytical proxies, not confirmed churn.
- Revenue represents historical gross purchase value, not profit.
- December 2011 is incomplete because the dataset ends on 9 December.
- Exact duplicate removal and description recovery involve documented assumptions.
- The dataset does not provide customer acquisition costs or product margins, so predictive customer lifetime value and profitability cannot be established.

## Repository Structure

```text
customer-lifecycle-and-segmentation-analytics/
├── dashboard/
│   └── app.py
├── data/
│   └── processed/
├── notebooks/
│   └── 01_dataset_exploration.ipynb
├── images/
├── reports/
├── src/
├── sql/
├── README.md
├── requirements.txt
└── .gitignore
```

## Running the Project Locally

Clone the repository:

```bash
git clone https://github.com/afreenbasha29-lgtm/customer-lifestyle-and-segmentation-analytics.git
cd customer-lifecycle-and-segmentation-analytics
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Author

Afreen

**Project focus:** Customer Analytics | Business Intelligence | Retail Analytics
