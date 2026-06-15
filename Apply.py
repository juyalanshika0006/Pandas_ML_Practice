import pandas as pd
df = pd.DataFrame({
    "IC50":[10,20,30]
})
def classify(x):
    if x < 20:
        return "Hit"
    else:
        return "Non-Hit"
df["Class"] = df["IC50"].apply(classify)
print(df)