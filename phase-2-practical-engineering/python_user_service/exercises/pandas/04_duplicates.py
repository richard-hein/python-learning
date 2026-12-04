import pandas as pd

data = {
    "instruction": [
        "What is Java?",
        "What is Python?",
        "What is Java?",
        "What is RAG?",
        "What is Python?"
    ],
    "response": [
        "Java is a programming language.",
        "Python is a programming language.",
        "Java is a programming language.",
        "RAG combines retrieval and generation.",
        "Python is a programming language."
    ]
}

df = pd.DataFrame(data)

cleaned_df = df.drop_duplicates()

print(df.duplicated())
print("Duplicate count:", df.duplicated().sum())
print("\n")

print(cleaned_df)
print("Original shape:", df.shape)
print("Cleaned shape: ", cleaned_df.shape)


# Duplicate detection by column
print(df.duplicated(subset=["instruction"]))

# Clean duplicate date by column
cleaned_df = df.drop_duplicates(
    subset=["instruction"],
    keep="first"
)