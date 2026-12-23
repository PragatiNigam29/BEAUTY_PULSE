
import pandas as pd

file_path = "../reviews_0-250.csv"

df = pd.read_csv(file_path)

print("Columns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())
