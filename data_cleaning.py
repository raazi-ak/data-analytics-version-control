# data_cleaning.py
import pandas as pd

# Example: cleaning missing data
df = pd.read_csv("data.csv")
df.dropna(inplace=True)
df.to_csv("cleaned_data.csv", index=False)
print("Data cleaned successfully!")
