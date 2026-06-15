import pandas as pd
df = pd.DataFrame({
    "Compound": ["DrugA","DrugB","DrugC"],
    "IC50": [15,32,8]
})

print(df)
print(df.head)
print(df.columns)
print(df.shape)