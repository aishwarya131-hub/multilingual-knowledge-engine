import pandas as pd

# Load dataset
df = pd.read_csv("billsum_clean.csv")

# 1. Drop nulls
df = df.dropna()

# 2. Drop duplicates
df = df.drop_duplicates()

# 3. Limit document length (keep first 1000 characters only)
df["document"] = df["document"].str[:1000]

# 4. Save cleaned dataset
df.to_csv("billsum_ready.csv", index=False)

print("✅ Preprocessing done! New dataset saved as billsum_ready.csv")
print("📊 Total rows after cleaning:", len(df))
