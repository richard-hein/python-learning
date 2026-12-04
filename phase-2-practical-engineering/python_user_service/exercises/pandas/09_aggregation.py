import pandas as pd

data = {
    "instruction": ["What is Java?", "What is Python?", "What is RAG?"],
    "category": ["Programming", "Programming", "AI"],
    "score": [10, 30, 20]
}

df = pd.DataFrame(data)

# Group by category and calculate the average score
result =df.groupby("category")["score"].agg(
    ["count","mean","max"]
)

print(result)