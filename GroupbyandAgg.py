import pandas as pd
#Put similar rows into groups and calculate something for each group.


df = pd.DataFrame({
    "Target":["EGFR","EGFR","TP53","TP53","TP53"],
    "IC50":[10,20,30,40,50]
})
#print(df.groupby("Target")["IC50"].mean())
print(df.groupby("Target")["IC50"].agg(
    ["mean","min","max"]
))
