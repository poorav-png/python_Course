import pandas as pd

data = {
    "Name": ["Poorav", "Jatin", "Yogesh"],
    "Age": [16, 19, 21],
    "Marks": [62, 64, 79]
}

df = pd.DataFrame(data)

print(df.head())   # shows first rows

# Find maximum marks
max_marks = df["Marks"].max()

print("Maximum marks:", max_marks)