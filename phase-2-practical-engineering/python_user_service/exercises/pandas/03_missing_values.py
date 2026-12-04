import pandas as pd

data = {
    "instruction": [
        "What is Java?",
        None,
        "What is RAG?",
        "What is Python?"
    ],
    "response": [
        "Java is a programming language.",
        "Python is a programming language.",
        None,
        "Python is a programming language."
    ]
}

df = pd.DataFrame(data)
cleaned_df = df.dropna()

# 1. Count missing values
print("Missing values:")
print(df.isnull().sum())
# 2. Remove rows containing missing values
print(cleaned_df)

# 3. Print the cleaned DataFrame
print(cleaned_df)

# 4. Print the cleaned DataFrame shape
print(cleaned_df)