import pandas as pd

data = {
    "Name": ["Amit", "Priya", "Rahul"],
    "Marks": [80, 92, 75]
}

df = pd.DataFrame(data)

print(df)
print("\nAverage marks:", df["Marks"].mean())
