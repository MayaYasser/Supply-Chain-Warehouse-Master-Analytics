# Final Report: E-Commerce Supply Chain & Inventory Analytics

## 1. Problem Statement & Objective
Build an end-to-end analytical workflow to clean supply chain/warehouse data, engineer predictive features, evaluate baseline models, compare cross-group signals, and establish a unified readiness scoring framework.

## 2. Data Sources & Preparation (Tasks 1–3)
- Cleaned raw dataset entries, handled missing/inconsistent values, and standardized column formatting for reliable downstream analysis.

## 3. Exploratory Data Analysis & Feature Engineering (Tasks 4–5)
- Explored distributions and relationships across variables (`EDA`).
- Engineered derived features and exported `engineered_supply_chain_data.csv` to support modeling and benchmarking.

## 4. Predictive Modeling (Task 6)
- Implemented `prediction_model.py` using `train_test_split` and a `RandomForestClassifier` baseline with accuracy and classification evaluation metrics.

## 5. Cross-Product Comparison & Unified Framework (Tasks 7–8)
- Built `cross_product_comparison.py` to compare summary metrics across groups/categories.
- Built `unified_success_framework.py` to normalize numeric signals into a `0–100` composite readiness score (`readiness_composite_score`) and readiness tiers (`Low`, `Medium`, `High`).

## 6. Presentation & Visuals Summary
- Key takeaways, pipeline architecture, and visual summaries are organized in this repository for stakeholder walkthroughs and final review.
