import pandas as pd

df = pd.read_csv("../output/classified_variants.csv")

summary = df["classification"].value_counts()

print(summary)

with open("../output/summary_report.txt", "w") as f:
    f.write("Variant Classification Summary\n\n")
    f.write(summary.to_string())