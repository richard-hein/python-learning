import pandas as pd

data = {
    "instruction": ["What is Java?", "What is Python?", "What is RAG?"],
    "category": ["Programming", "Programming", "AI"],
    "score": [10, 30, 20]
}

df = pd.DataFrame(data)

# TODO 1: Sort by score from highest to lowest
df.sort_values(by="score", ascending=False)

# TODO 2: Sort by instruction alphabetically
df.sort_values(by="instruction", ascending=True)