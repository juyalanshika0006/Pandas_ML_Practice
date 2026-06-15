import pandas as pd
#concat =stack tables
ic50 = pd.DataFrame({
    "Compound":["A","B","C"],
    "IC50":[10,20,30]
})
tox = pd.DataFrame({
    "Compound":["A","B","C"],
    "Toxicity":[2,8,1]
})
print(pd.concat([ic50,tox]))