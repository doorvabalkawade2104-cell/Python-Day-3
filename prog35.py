import pandas as pd
data = {
    "Name": ["Rohan","Harshita","Tanmay","Chitra","Chitra"],
    "Marks":[78,65,None,85,85],
    "Attendance": [72,56,42,None,None]
}
df = pd.DataFrame(data)
print(df)
#Identify Missing Values
print(df.isnull())

#Count the missing values Column wise
print(df.isnull().sum())

#Remove records containing missing values
clean_df = df.dropna()
print(clean_df)

#Fill Missing Values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
print(df)

#Identify Duplicate Values
print(df.duplicated())

#remove Duplicate Records
df = df.drop_duplicates()
print(df)

