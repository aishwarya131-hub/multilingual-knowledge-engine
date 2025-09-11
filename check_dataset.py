import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("billsum_clean.csv")

# Show first 5 rows
print("🔎 First 5 samples:")
print(df.head())

# Show dataset size
print("\n📊 Total rows:", len(df))
