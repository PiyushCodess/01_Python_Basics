import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name": ["Alice", None, "Charlie", "David"],
    "age": [25, 30, None, 40],
    "score": [85, np.nan, 90, 95]
})

df['name'] = df['name'].fillna("Unknown")
df['age'] = df['age'].fillna(df['age'].mean())
df_clean = df.dropna(subset=['score'])

summary = df_clean.describe(include='all')
print("Cleaned DataFrame:\n", df_clean)
print("\nSummary:\n", summary)

df_clean.to_csv("01_Python_Basics/cleaned_summary.csv", index=False)
