from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

DATA_DIR = Path(__file__).parent.parent.parent / "data"

df = pd.read_json(
    DATA_DIR / "cleaned_training_data.jsonl",
    lines=True
)

# 80/20 split
train_df, test_df = train_test_split(
    df,
    # reserves 20% of the records for testing, the remaining 80% goes to training
    test_size=0.2,
    # random split reproducible
    random_state=42
)

print("Original:", len(df))
print("Training:", len(train_df))
print("Testing:", len(test_df))
