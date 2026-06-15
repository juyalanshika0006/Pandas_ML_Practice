import pandas as pd
df = pd.DataFrame({
    "Compound":["A","B","A","B"],
    "Target":["EGFR","EGFR","TP53","TP53"],
    "IC50":[10,20,30,40]
})
pd.pivot_table(
    df,
    values="IC50",
    index="Target",
    columns="Compound"
)
print(df)