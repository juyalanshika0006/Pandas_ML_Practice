import pandas as pd
df=pd.DataFrame({
    "Compound":["A","B","C"],
    "IC50":[10,None,30]#NaN means not a number, basically data is missing .
})
print(df)
#Detecting missing values
print(df.isnull())
#Counting missing values
print(df.isnull().sum())
#Remove missing values
print(df.dropna())
#Filling missing values
print(df.fillna(20))
#Sorting values
print(df.sort_values("IC50"))#Ascending values
print(df.sort_values("IC50",ascending=False))#Descending values
#Adding new columns
df["Hit"] =df["IC50"]<20
print(df)