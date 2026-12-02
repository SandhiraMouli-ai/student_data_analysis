import pandas as pd

data = {"Name": ["Asha", "Bala", "Charan", "Divya", "Ezhil"],
        "Maths": [88, 67, 91, 76, 82],
        "Science": [92, 73, 86, 81, 79]}
df = pd.DataFrame(data)
df["Average"] = df[["Maths", "Science"]].mean(axis=1)
print(df.sort_values("Average", ascending=False).to_string(index=False))
print("\nClass average:", round(df["Average"].mean(), 2))
