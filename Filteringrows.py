# how to filter screening hits and stuff with a particular condition 
import pandas as pd
df = pd.DataFrame({
    "Compound":["A","B","C"],
    "IC50":[15,32,8],
    "Toxicity":[4,7,2]
})
(df["IC50"]<20)# to get the output in boolean form 
print(df[df["IC50"]<20])# to get the output in proper tabular form 
print(df[(df["IC50"] < 20) & (df["Toxicity"] < 5)])#for multiple columns
