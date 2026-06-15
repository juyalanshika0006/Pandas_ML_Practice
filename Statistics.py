import pandas as pd
df = pd.DataFrame({
    "IC50":[15,32,8,50]
})
print(df["IC50"].mean())
#Standard Deviation:measures spread of values,Large std = values vary a lot, Small std = values are similar and In screening data, this helps assess variability.
print(df["IC50"].std())
print(df.describe())#to get the quick report of dataset
df=pd.DataFrame({
    "Status":["Hit","Hit","Fail","Hit","Fail"]
})
print(df["Status"].value_counts())