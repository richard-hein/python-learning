from pathlib import Path
import pandas as pd
import numpy as np

DATA_DIR = Path(__file__).parent.parent.parent / "data"

# load datasets
source_a = pd.read_csv(DATA_DIR / "source_a.csv")
source_b = pd.read_csv(DATA_DIR / "source_b.csv")

# combine both datasets
df = pd.concat(
    [source_a, source_b],
    ignore_index=True
)

# trimming white spaces
df["instruction"] = df["instruction"].str.strip()
df["response"] = df["response"].str.strip()

# change empty string tabular values to NaN bz dropna() only remove NaN 
df= df.replace(r"^\s*$", np.nan, regex=True)

df = df.dropna(subset=["instruction", "response"])

# drop duplicate
df = df.drop_duplicates(
    subset=["instruction", "response"]
)



print("Combined dataset: ")
print(df)
print("\nDataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())


output_path = DATA_DIR / "cleaned_training_data.jsonl"

df.to_json(
    output_path,
    orient="records", # each row to JSON record
    lines=True,       # each JSON lines separate
    force_ascii=False # preserves UNICODE characters instead of escaping them
)

print(f"Cleaned dataset exported to : {output_path}")