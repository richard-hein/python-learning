import pandas as pd

data = {
    "question": [
        "What is Java?",
        "What is Python?",
        "What is RAG?"
    ],
    "answer": [
        "Java is a programming language.",
        "Python is a programming language.",
        "RAG combines retrieval and generation."
    ],
    "score": ["10", "20", "30"]
}

df = pd.DataFrame(data)


# Rename question to instruction
df = df.rename(columns={
    "question": "instruction",
    "answer": "response"
})

# Convert score from string to integer
df["score"] = df["score"].astype(int)


df["instruction_length"] = df["instruction"].apply(len)
print(df)
print(df.dtypes)
