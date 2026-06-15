import pandas as pd 
df = pd.DataFrame({
    "Compound":["A","A","B","C"]
})
#print(df.duplicated())#the one which says true means at that locus , duplication occured.
print(pd.melt(df))
