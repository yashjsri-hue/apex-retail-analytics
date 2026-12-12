# APEX – Retail Analytics

## Project Overview

APEX – Retail Analytics is an end-to-end retail business analytics project designed to analyze sales performance, customer behavior, product performance, and marketing campaign effectiveness.

The project covers data cleaning, data validation, exploratory data analysis (EDA), SQL-based business analysis, KPI development, Power BI dashboard creation, and actionable business recommendations.

## Project Objectives

- Clean and prepare multiple retail datasets using Python.
- Identify missing values, duplicate records, and invalid data.
- Perform exploratory data analysis.
- Analyze sales, customers, products, and marketing campaigns.
- Calculate key business performance indicators.
- Develop an Executive Dashboard using Power BI.
- Convert analytical findings into business insights and recommendations.

## Tools & Technologies

- **Python:** Data cleaning and preprocessing.
- **MySQL:** Database management.
- **SQL:** Data validation and business analysis.
- **phpMyAdmin:** Database administration.
- **Power BI:** Dashboard development and visualization.
- **DAX:** KPI calculations.
- **Pandas:** Data manipulation and preprocessing.
- **OBS Studio:** Presentation recording.

## Dataset Overview

The project contains four retail datasets.

| Dataset | Cleaned Records |
|---|---:|
| Orders | 1,850 |
| Customers | 420 |
| Products | 31 |
| Marketing Campaigns | 60 |
| **Total** | **2,361** |

## Data Cleaning & Validation

Data cleaning and preprocessing were performed using Python.

Key activities included:

- Identifying and handling missing values.
- Detecting and removing duplicate order records.
- Recovering three missing Customer IDs using available information.
- Identifying invalid order quantities, unit prices, discounts, and delivery days.
- Validating product cost and list price values.
- Identifying negative marketing spend and invalid click counts.
- Converting date fields into appropriate formats.
- Creating cleaned datasets for SQL analysis and Power BI.

## Key Performance Indicators (KPIs)

The Executive Dashboard presents five major business KPIs.

| KPI | Result |
|---|---:|
| Total Revenue | ₹30.95M |
| Total Orders (Rows) | 1,850 |
| Total Customers | 420 |
| Total Products | 31 |
| Total Marketing Campaigns | 60 |

These indicators provide an executive-level overview of the retail business.

## Executive Dashboard

![APEX Executive Dashboard](Executive_Dashboard.png)

The Power BI Executive Dashboard includes five KPIs and four supporting visualizations.

## Business Analysis & Insights

### 1. Quarterly Revenue Trend

**Observation:**
- Q2 recorded the highest revenue.
- Revenue declined during Q3.
- Q4 showed a recovery.

**Insight:** Revenue performance varied across quarters, indicating changes in business performance over time.

**Recommendation:** Investigate seasonal demand patterns and strengthen sales strategies during weaker quarters.

### 2. Revenue by Product Category

**Observation:**
- Electronics generated the highest revenue.
- Sports ranked second.
- Beauty, Fashion, and Home followed.

**Insight:** Electronics and Sports are important revenue-generating categories.

**Recommendation:** Prioritize inventory planning and marketing for high-performing categories while evaluating opportunities to improve lower-performing categories.

### 3. Revenue by Sales Channel

**Observation:**

| Sales Channel | Revenue | Revenue Share |
|---|---:|---:|
| Mobile App | ₹9.94M | 32.13% |
| Website | ₹9.84M | 31.79% |
| Marketplace | ₹7.35M | 23.76% |
| Store | ₹3.81M | 12.32% |

**Insight:** Mobile App and Website together contribute approximately 63.92% of the analyzed revenue.

**Recommendation:** Continue strengthening digital sales channels while exploring opportunities to improve physical store performance.

### 4. Top 5 States by Revenue

**Observation:**

| State | Revenue |
|---|---:|
| Maharashtra | ₹6.92M |
| Karnataka | ₹5.15M |
| Telangana | ₹3.22M |
| Rajasthan | ₹3.13M |
| Tamil Nadu | ₹2.98M |

**Insight:** Maharashtra and Karnataka are the leading revenue-generating states among the five analyzed.

**Recommendation:** Evaluate targeted regional marketing campaigns and study customer preferences in high-performing states.

## Business Recommendations

1. Investigate quarterly revenue fluctuations and improve sales planning.
2. Prioritize high-performing product categories.
3. Strengthen digital sales channels while evaluating store performance.
4. Develop targeted regional marketing strategies based on state-level revenue.

These recommendations are proposed business actions based on the analytical findings.

## Repository Structure

| File | Description |
|---|---|
| `.gitignore` | Excludes unnecessary files from version control |
| `APEX1.pbix` | Power BI Executive Dashboard |
| `Apex Rec1 11Th Dec 2026.mp4` | Presentation recording |
| `Executive_Dashboard.png` | Executive Dashboard screenshot |
| `KPI_Calculations.docx` | KPI calculations and explanations |
| `Recommendations_Justification.docx` | Justification for business recommendations |
| `apex_data_cleaning.py` | Python data cleaning script |
| `customers_cleaned.csv` | Cleaned customer dataset |
| `marketing_cleaned.csv` | Cleaned marketing dataset |
| `orders_cleaned.csv` | Cleaned orders dataset |
| `products_cleaned.csv` | Cleaned product dataset |

## Key Learnings

- Python-based data cleaning and preprocessing.
- SQL queries and relational database analysis.
- Data quality assessment and validation.
- Exploratory data analysis.
- DAX-based KPI calculations.
- Power BI dashboard development.
- Business insight generation and recommendations.
- Presentation of analytical findings.

## Project Outcome

Successfully prepared and analyzed four retail datasets containing 2,361 records, performed data validation and SQL-based analysis, developed an Executive Power BI Dashboard with five KPIs and four analytical visualizations, and presented actionable business recommendations.

## Author

**MCA Data Science Graduate**

Skills: Python | SQL | MySQL | Power BI | Tableau | Excel | Data Analytics

---

*This project demonstrates a practical end-to-end retail analytics workflow, from raw data cleaning and validation to executive reporting and business decision support.*