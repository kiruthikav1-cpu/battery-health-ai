import os
import pandas as pd

folder = os.path.join("datasets", "data")

print("Folder exists:", os.path.exists(folder))

files = [f for f in os.listdir(folder) if f.endswith(".csv")]

print("Total CSV Files:", len(files))

print("First 5 Files:")
print(files[:5])

df = pd.read_csv(os.path.join(folder, files[0]))

print("\nDataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)
print("\nFirst 5 Rows:")
print(df.head())