from datasets import load_dataset
import pandas as pd

# 1. Load BillSum dataset (training split)
dataset = load_dataset("billsum", split="train")

# 2. Convert to DataFrame
df = pd.DataFrame(dataset)

# 3. Keep only needed columns
df = df[['text', 'summary']].rename(columns={"text": "document"})

# 4. Clean text (remove extra spaces, line breaks)
def clean_text(t):
    return " ".join(t.split())

df['document'] = df['document'].apply(clean_text)
df['summary'] = df['summary'].apply(clean_text)

# 5. Save for later training
df.to_csv("billsum_clean.csv", index=False)

print("✅ Dataset saved as billsum_clean.csv")
print(df.head())
