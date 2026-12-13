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
## Task 4: Exploratory Data Analysis (EDA)
In this task, exploratory data analysis was performed to uncover early patterns, insights, and data characteristics:
- **Dataset Overview:** Verified data types, missing values, and summary statistics using Python (`pandas`, `matplotlib`, `seaborn`).
- **Distribution Analysis:** Analyzed numerical metrics and categorical features across product lines.
- **Key Insights:** Identified data trends, verified structural integrity, and laid the groundwork for feature engineering and advanced predictive modeling.
## Task 5: Feature Engineering
In this task, engineered features were created from the cleaned dataset to support downstream modeling and analytics:
- **Engagement & Metric Ratios:** Computed combined engagement totals and ratios where applicable.
- **Text & Structural Features:** Extracted text length/word count indicators to capture content characteristics.
- **Model-Ready Output:** Structured the updated dataset for feature selection and predictive modeling (`engineered_supply_chain_data.csv`).
## Task 6: Building the Prediction Model
In this task, a predictive modeling workflow was implemented on the engineered dataset:
- **Train/Test Split:** Divided numeric features and target labels into training and testing sets.
- **Model Training:** Trained a `RandomForestClassifier` to predict target outcomes.
- **Model Evaluation:** Evaluated accuracy and classification metrics to establish a baseline model.
## Task 7: Cross-Product Comparison & Genre Insights
In this task, performance signals and key features were compared across groups/products to distinguish universal drivers from category-specific patterns:
- **Cross-Group Aggregation:** Summarized mean, dispersion, and volume across product/category segments (`cross_product_comparison.py`).
- **Signal Comparison:** Identified consistent vs. varying indicators to guide cross-product benchmarking.

## Task 8: Unified Genre-Level Success Framework
In this task, features and model signals were consolidated into a single scoring framework (`unified_success_framework.py`):
- **Feature Normalization:** Scaled key numeric indicators onto a unified range for fair comparison.
- **Composite Readiness Score:** Built a standardized `0–100` readiness score and tier classification (`Low`, `Medium`, `High`) to evaluate candidates consistently.
## Task 9: Final Report, Documentation & Presentation
Consolidated the end-to-end workflow—from data cleaning and feature engineering to predictive modeling, cross-product comparison, and the unified scoring framework—into `FINAL_REPORT.md` and supporting repository documentation.

## Task 10: Final Submission, Review & Reflection
Completed the final repository quality check, prepared walkthrough notes for mentor review, and documented individual growth and takeaways in `REFLECTION_AND_SUBMISSION.md`.
