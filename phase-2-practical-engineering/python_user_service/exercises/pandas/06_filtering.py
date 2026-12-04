import pandas as pd

data = {
    "instruction": [
        "What is Java?",
        "What is Python?",
        "What is RAG?",
        "What is Spring Boot?"
    ],
    "category": [
        "Programming",
        "Programming",
        "AI",
        "Framework"
    ]
}

df = pd.DataFrame(data)

print(df["instruction"])

print(df[df["category"] == "Programming"])

filtered = df[
    (df["category"] == "Programming") &
    (df["instruction"].str.contains("Java"))
]

print(filtered)
