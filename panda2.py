import pandas as pd

data={"Name": ["Poorav","Jatin","Yogesh"], "Age": [16,19,21],"Marks" : [62,64,79]}
df=pd.DataFrame(data)
print(df.head)