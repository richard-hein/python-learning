
import pandas as pd


# Sample training data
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


# Create DataFrame
df = pd.DataFrame(data)


# Inspect DataFrame
print("Full DataFrame:")
print(df)

print("\nFirst five rows:")
print(df.head())

print("\nDataFrame shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nDataFrame information:")
df.info()

print("\nStatistical summary:")
print(df.describe())
