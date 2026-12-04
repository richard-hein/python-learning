
from pathlib import Path
import pandas as pd


# Project data directory
DATA_DIR = Path(__file__).parent.parent.parent / "data"


# Load CSV dataset
csv_path = DATA_DIR / "training_data.csv"
csv_df = pd.read_csv(csv_path)

print("CSV Dataset:")
print(csv_df.head())
print("Shape:", csv_df.shape)


# Load JSONL dataset
jsonl_path = DATA_DIR / "training_data.jsonl"
jsonl_df = pd.read_json(jsonl_path, lines=True)

print("\nJSONL Dataset:")
print(jsonl_df.head())
print("Shape:", jsonl_df.shape)
