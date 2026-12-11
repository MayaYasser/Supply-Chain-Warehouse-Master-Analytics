import numpy as np
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_supply_chain_data.csv")

# Example feature engineering steps (adjust column names to match dataset)
# 1. Engagement ratio example
if {"likes", "comments", "views"}.issubset(df.columns):
  df["engagement_total"] = df["likes"] + df["comments"]
  df["engagement_rate"] = np.where(
      df["views"] > 0, df["engagement_total"] / df["views"], 0
  )

# 2. Text length feature example
text_col = next((c for c in ["text", "review", "content"] if c in df.columns), None)
if text_col:
  df["text_char_count"] = df[text_col].astype(str).str.len()
  df["text_word_count"] = df[text_col].astype(str).str.split().str.len()

# 3. Save engineered dataset
df.to_csv("engineered_supply_chain_data.csv", index=False)
print("Feature engineering completed successfully!")
