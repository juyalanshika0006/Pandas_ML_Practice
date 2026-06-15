import pandas as pd
df = pd.DataFrame({
    "ID":["CMP_001","CMP_002"]
})
print(df["ID"].str.split("_"))
