import pandas as pd


users = pd.DataFrame({
    "user_id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"]
})

orders = pd.DataFrame({
    "user_id": [1, 2],
    "amount": [100, 200]
})


result = pd.merge(
    users,
    orders,
    on="user_id",
    how="left"
)

print(result)