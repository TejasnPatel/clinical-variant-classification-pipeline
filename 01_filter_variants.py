import pandas as pd

df = pd.read_csv("../data/sample_variants.csv")

# Keep rare variants only
filtered = df[df["frequency"] < 0.01]

filtered.to_csv("../output/filtered_variants.csv", index=False)

print("Filtering complete")