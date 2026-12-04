from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent.parent.parent / "data"

df = pd.read_json(
    DATA_DIR / "cleaned_training_data.jsonl",
    lines=True
)

# TODO 1: Calculate instruction length
df["instruction_length"] = df["instruction"].str.len()

# TODO 2: Calculate response length
df["response_length"] = df["response"].str.len()

# TODO 3: Display response length statistics
print(df["response_length"].describe())

# TODO 4: Find instructions that appear more than once
print(df[df.duplicated(
    subset=["instruction"],
    keep=False
)])

# Filter short responses
short_responses = df[df["response_length"] < 20]

print(short_responses)