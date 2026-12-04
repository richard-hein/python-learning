from pathlib import Path
import pandas as pd


data = {
    "instruction": [
        "What is Java?",
        "What is Python?",
        "What is RAG?"
    ],
    "response": [
        "Java is a programming language.",
        "Python is a programming language.",
        "RAG combines retrieval and generation."
    ]
}

# df = pd.DataFrame(data)
# df = pd.read_csv(Path(__file__).parent.parent/ "data"/ "training_data.csv")

df = pd.read_json(
    Path(__file__).parent.parent / "data" / "training_data.jsonl",
    lines=True
)


print(df.head())
print(df.shape)
print(df.isnull().sum())

# print(df)
# print(df.head())       # First five rows
# print(df.shape)        # Number of rows and columns
# print(df.columns)     # Column names
# print(df.info())      # Column types and missing values
# print(df.describe())  # Statistical summary