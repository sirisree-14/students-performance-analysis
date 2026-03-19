import pandas as pd

data = pd.read_csv("data.csv")

print("Dataset:\n", data)

print("\nAverage Marks:", data["marks"].mean())

print("\nTop Student:")
print(data.loc[data["marks"].idxmax()])

print("\nSubject-wise Average:")
print(data.groupby("subject")["marks"].mean())