# customer_behavior_analysis
An end-to-end Data Analytics project analyzing customer shopping behavior using Python, SQL, and Power BI. Includes data cleaning, exploratory data analysis (EDA), SQL-based business insights, and interactive dashboard visualization to understand customer purchasing patterns, spending behavior, product preferences, and business opportunities.

# 📊 Data Analytics Project – End-to-End Data Analysis

## 1. Overview

This project demonstrates an end-to-end data analytics workflow, transforming raw data into meaningful business insights using Python, SQL, Power BI, and Gamma.

The project focuses on understanding the dataset, identifying patterns and trends, cleaning and processing data, performing SQL-based analysis, and presenting actionable insights through an interactive Power BI dashboard and a professional presentation.

**Project Objective:**
To analyze raw business data, extract meaningful insights, and support data-driven decision-making through data analytics and visualization.

## 2. Dataset

The project uses a structured CSV dataset containing business-related information.

**Dataset File:** `customer_shopping_behavior.csv`

The dataset includes information such as:

- Customer ID
- Age
- Gender
- Item Purchased
- Product Category
- Purchase Amount
- Location
- Season
- Subscription Status
- Shipping Type
- Discount Applied
- Payment Method
- Review Rating
- Previous Purchases
- Purchase Frequency

The dataset is used to identify customer purchasing patterns, product performance, revenue trends, and customer behavior.

## 3. Tools & Technologies

| Tool                 | Purpose                                   |
| -------------------- | ----------------------------------------- |
| Python               | Data processing and analysis              |
| Pandas               | Data manipulation and cleaning            |
| NumPy                | Numerical operations                      |
| Matplotlib / Seaborn | Exploratory data visualization            |
| MySQL / SQL Server   | Database management and SQL analysis      |
| SQL                  | Data querying and business analysis       |
| Power BI             | Interactive dashboard development         |
| Gamma                | Professional presentation creation        |
| VS Code              | Python development environment            |
| Git & GitHub         | Project version control and documentation |

## 4. Project Workflow

### Step 1: Data Loading

- Imported the dataset using Python.
- Loaded CSV files using Pandas.
- Examined the dataset structure and dimensions.
- Reviewed column names and data types.

### Step 2: Exploratory Data Analysis (EDA)

Performed EDA to understand the dataset and discover useful patterns.

- Analyzed dataset structure using `df.info()`.
- Generated statistical summaries using `df.describe()`.
- Identified missing values and duplicate records.
- Analyzed categorical and numerical columns.
- Explored customer purchasing behavior.
- Identified trends and relationships between variables.

### Step 3: Data Cleaning & Preprocessing

Prepared the raw dataset for accurate analysis.

- Handled missing values.
- Checked and removed duplicate records where necessary.
- Standardized column names.
- Corrected data types.
- Handled inconsistent values.
- Created new analytical columns.
- Prepared the cleaned dataset for database integration.

### Step 4: SQL Analysis – MySQL / SQL Server

Loaded the cleaned dataset into a relational database and performed SQL-based analysis.

Key SQL concepts used:

- SELECT and WHERE
- GROUP BY and ORDER BY
- Aggregate functions (SUM, AVG, COUNT)
- CASE statements
- Subqueries
- Common Table Expressions (CTEs)
- Joins
- Filtering and segmentation

**Business Analysis Examples:**

- Customer segmentation based on purchase history.
- Revenue analysis by gender and product category.
- Average purchase amount analysis.
- Product and category performance.
- Discount and subscription analysis.
- Shipping method comparison.
- Customer purchasing frequency analysis.

### Step 5: Power BI Dashboard

Connected the analyzed data to Power BI and developed an interactive dashboard.

Dashboard highlights:

- Total Revenue
- Total Customers
- Average Purchase Amount
- Customer Segmentation
- Product Category Analysis
- Gender-Based Purchasing Analysis
- Sales and Purchase Trends
- Subscription Analysis
- Shipping and Payment Method Analysis

The dashboard helps users understand business performance and customer behavior through interactive visualizations.

### Step 6: Presentation Using Gamma

Created a professional project presentation using Gamma.

The presentation includes:

- Project Introduction
- Business Problem
- Dataset Overview
- Tools and Technologies
- Data Cleaning Process
- Exploratory Data Analysis
- SQL Analysis
- Power BI Dashboard
- Key Findings
- Business Recommendations
- Conclusion

## 5. Power BI Dashboard

The Power BI dashboard provides a visual overview of customer purchasing behavior and business performance.

**Dashboard Features:**

- Interactive charts and graphs.
- KPI cards for important business metrics.
- Customer and product-level insights.
- Category-wise analysis.
- Dynamic filtering and comparisons.

**Dashboard Preview:**

*Add your Power BI dashboard screenshot here.*

## 6. Results & Key Insights

The project transforms raw customer data into meaningful business insights.

Key outcomes:

- Identified customer purchasing patterns.
- Analyzed revenue across different product categories.
- Evaluated customer segments based on purchase history.
- Examined the relationship between discounts and purchasing behavior.
- Compared shipping and payment preferences.
- Developed an interactive dashboard for business reporting.
- Presented findings and recommendations in a structured presentation.

**Business Value:**
The analysis helps businesses better understand customers, evaluate sales performance, identify purchasing trends, and make informed business decisions.

## 7. How to Run the Project

### Prerequisites

Install the following tools:

- Python 3.x
- VS Code or Jupyter Notebook
- MySQL Workbench or SQL Server Management Studio
- Power BI Desktop

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-repository.git
```

### Step 2: Navigate to the Project Folder

```bash
cd your-repository
```

### Step 3: Install Required Python Libraries

```bash
pip install pandas numpy matplotlib seaborn sqlalchemy pymysql
```

For SQL Server connectivity, install the appropriate SQL Server driver and Python connector if required.

### Step 4: Add the Dataset

Place the CSV dataset inside the project directory.

```text
project-folder/
│
├── dataset/
│   └── customer_shopping_behavior.csv
│
├── python/
│   └── data_analysis.py
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi/
│   └── dashboard.pbix
│
├── presentation/
│   └── project_presentation.pdf
│
└── README.md
```

### Step 5: Run Python Analysis

```bash
python python/data_analysis.py
```

### Step 6: Execute SQL Queries

- Open MySQL Workbench or SQL Server Management Studio.
- Connect to your database.
- Import or load the cleaned dataset.
- Execute the SQL queries from the `sql/` folder.

### Step 7: Open Power BI Dashboard

- Open Power BI Desktop.
- Load the processed dataset or connect to your database.
- Open the `.pbix` dashboard file.
- Refresh the data if necessary.

### Step 8: View the Presentation

Open the project presentation PDF to understand the complete analysis and business findings.

## 8. Project Deliverables

- Python data analysis and cleaning scripts.
- Exploratory Data Analysis (EDA).
- SQL queries and business analysis.
- Interactive Power BI dashboard.
- Gamma project presentation.
- Project documentation.

## 9. Skills Demonstrated

- Python Programming
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Pandas & NumPy
- SQL & Database Management
- MySQL / SQL Server
- Data Visualization
- Power BI Dashboard Development
- Business Intelligence
- Data Interpretation
- Analytical Thinking
- Data-Driven Decision Making

