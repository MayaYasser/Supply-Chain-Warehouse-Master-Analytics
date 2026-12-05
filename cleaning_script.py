import re
import pandas as pd

# Data Cleaning & Text Preprocessing for Supply Chain Dataset

# Load dataset
df = pd.read_csv('supply_chain_data.csv')

# 1. Remove duplicates
df = df.drop_duplicates()

# 2. Text Preprocessing Function (Remove URLs, emojis, special characters, and lowercase)
def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'[^\w\s]', '', text)
    return text

# Apply cleaning to text column (استبدلي 'text' باسم عمود النص عندك لو مختلف)
if 'text' in df.columns:
    df['cleaned_text'] = df['text'].apply(clean_text)

# 3. Convert engagement metrics to numeric fields if applicable
# df['metrics'] = pd.to_numeric(df['metrics'], errors='coerce').fillna(0)

# Save cleaned data
df.to_csv('cleaned_supply_chain_data.csv', index=False)
print("Data cleaning completed successfully!")
