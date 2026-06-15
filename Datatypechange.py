import pandas as pd
df = pd.DataFrame({
    "IC50":["10","20","30"]
})
df["IC50"]=df["IC50"].astype(float)
print(df)