# 📦 E-Commerce Supply Chain & Inventory Analytics

An end-to-end data analytics project focused on cleaning, transforming, and preparing supply chain and inventory master data using Python and Pandas, designed for advanced visualization.

## 🚀 Project Overview
This project simulates real-world supply chain data engineering tasks. The goal is to take raw, messy inventory and product datasets, process them programmatically, and build a clean relational foundation ready for business intelligence reporting (Tableau/Power BI).

## 🛠️ Tech Stack & Libraries
* **Python** (Core programming language)
* **Pandas** (Data cleaning, transformation, and relational merging)
* **Jupyter Notebook / Python Script** (Workflow execution)

## 📊 Key Steps & Pipeline
1. **Data Profiling & Inspection:** Loaded raw inventory data to identify structural issues, missing values, and anomalies.
2. **Data Cleaning:** Handled missing values, removed duplicate rows, and standardized data types across columns.
3. **Relational Merging:** Performed an inner/left join to merge inventory records with the product catalog using `product_id`.
4. **Master Dataset Export:** Exported a clean, structured master dataset containing ~30 columns ready for exploratory data analysis and visualization.

## 📈 Next Steps
* Importing the clean master dataset into Tableau.
* Building interactive dashboards to monitor stock levels, turnover rates, and regional sales distribution.
## Task 3: Data Cleaning & Text Preprocessing
In this task, the supply chain dataset was cleaned and prepared for analysis using Python and Pandas:
- Removed duplicate rows to maintain data integrity.
- Handled missing values.
- Built a text preprocessing function to convert text to lowercase, remove URLs, and strip out special characters/emojis.
- Standardized the dataset into a clean format and saved it as `cleaned_supply_chain_data.csv`.
