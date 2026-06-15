import pandas as pd
df=pd.read_csv("Compounds.csv")
print(df)
print(df.head)#will print first 5 rows, do df.head(10) for large datasets.
print(df.tail)#useful for checking whether the file loaded correctly.
df.info()#here object=text and int64 is equal to the integer
#It is useful because biological datasets often contain mixed data types.
