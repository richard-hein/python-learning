import pandas as pd

data = {
    "instruction": [
        "  What is JAVA?  ",
        "What is Python? ",
        "  What is RAG? "
    ],
    "response": [
        " Java is a programming language. ",
        " Python is a programming language. ",
        " RAG combines retrieval and generation. "
    ]
}

df = pd.DataFrame(data)

# 1. Remove leading and trailing whitespace
df["instruction"] = df["instruction"].str.strip()
df["response"] = df["response"].str.strip()
# 2. Convert instruction text to lowercase
df["instruction"] = df["instruction"].str.lower()
df["response"] = df["response"].str.lower()
# 3. Print the cleaned DataFrame
print(df)