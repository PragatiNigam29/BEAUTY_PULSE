import pandas as pd

file_path = "../product_info.csv"

df = pd.read_csv(file_path)

print("Columns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())