import pandas as pd
df = pd.DataFrame({
    "Status":[1,0,1]
})
df["Status"] = df["Status"].map({
    1:"Hit",
    0:"Fail"
})
print(df)
