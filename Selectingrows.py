import pandas as pd
df=pd.DataFrame({
    "Gene":["TP53","EGFR","BRCA1"],
    "Expression":[20,45,30]
})
#.iloc[] = position based selection
print(df)
print(df.iloc[0])
print(df.iloc[2,1])#rows and columns
#.loc[]=Label-selection
#this became powerful when labels are names instead of numbers.
df=df.set_index("Gene")#set_index() is used to change one or more columns into the row index of a DataFrame.
print(df)
print(df.loc["EGFR"])