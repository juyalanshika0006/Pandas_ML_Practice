import pandas as pd
#for bar plot
df = pd.DataFrame({
    "Compound":["A","B","C"],
    "IC50":[10,20,30]
})
#df.plot(
 #   x="Compound",
  #  y="IC50",
   # kind="bar"
#)
df["IC50"].plot(kind="hist")

import matplotlib.pyplot as plt
plt.show()
