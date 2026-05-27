import pandas as pd

df = pd.read_csv("../output/filtered_variants.csv")

def classify(row):
    if row["clinvar"] == "pathogenic" and row["impact"] == "high":
        return "Pathogenic"
    elif row["impact"] == "high":
        return "Likely Pathogenic"
    else:
        return "VUS"

df["classification"] = df.apply(classify, axis=1)

df.to_csv("../output/classified_variants.csv", index=False)

print("Classification complete")