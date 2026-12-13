import numpy as np
import pandas as pd

# Load engineered dataset
df = pd.read_csv("engineered_supply_chain_data.csv")

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

if numeric_cols:
  # Normalize numeric features to [0, 1] scale and compute a composite readiness score
  norm_df = pd.DataFrame(index=df.index)
  for col in numeric_cols:
    col_min = df[col].min()
    col_max = df[col].max()
    if col_max > col_min:
      norm_df[col] = (df[col] - col_min) / (col_max - col_min)
    else:
      norm_df[col] = 0.0

  df["readiness_composite_score"] = norm_df.mean(axis=1) * 100
  df["readiness_tier"] = pd.cut(
      df["readiness_composite_score"],
      bins=[-1, 33, 66, 100],
      labels=["Low", "Medium", "High"],
  )

  df.to_csv("unified_framework_scored_data.csv", index=False)
  print("Unified scoring framework applied successfully.")
  print(df[["readiness_composite_score", "readiness_tier"]].head())
else:
  print("Unified framework ready; add numeric features to compute scores.")
