import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv('cleaned_supply_chain_data.csv')

# 1. Exploratory Data Analysis: Summary & Insights
print("--- Dataset Info ---")
print(df.info())

print("\n--- Summary Statistics ---")
print(df.describe())

# 2. Check value counts or trends if columns exist
# Example: analyzing numeric metrics distribution
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
print("\nNumeric Columns Found:", list(numeric_cols))

print("EDA script template ready and executed successfully!")
