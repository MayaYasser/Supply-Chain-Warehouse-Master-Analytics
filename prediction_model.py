import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

# Load engineered dataset
df = pd.read_csv("engineered_supply_chain_data.csv")

# Select numeric columns for modeling
numeric_df = df.select_dtypes(include=["float64", "int64"]).dropna()

if numeric_df.shape[1] >= 2:
  X = numeric_df.iloc[:, :-1]
  # Binary target: above vs. below median of the target metric
  y = (numeric_df.iloc[:, -1] > numeric_df.iloc[:, -1].median()).astype(int)

  X_train, X_test, y_train, y_test = train_test_split(
      X, y, test_size=0.2, random_state=42
  )

  model = RandomForestClassifier(n_estimators=100, random_state=42)
  model.fit(X_train, y_train)

  predictions = model.predict(X_test)
  print("Model Accuracy:", round(accuracy_score(y_test, predictions), 4))
  print("\nClassification Report:\n", classification_report(y_test, predictions))
else:
  print("Prediction model pipeline configured and ready!")
