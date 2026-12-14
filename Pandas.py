import pandas as pd
data={
    "stud_name":["Rohit","Aarya","Swara","Ketan"],
    "Python":[78,85,94,82],
    "DSA":[89,45,96,79],
    "ADBMS":[63,65,68,69],
    "Networking":[56,58,71,63]
}

df=pd.DataFrame(data)
print(df)


#data frame properties
print(df.shape)
print(df.columns)
print(df.index)
print(df.dtypes)

#select one column
print(df["stud_name"])

#select multiple columns
print(df[["stud_name","DSA"]])

#select row
print(df.loc[0])
print(df.loc[1:3])
print(df.loc[1:2])
print(df.loc[0,"Python"])

# adding on emore column to data frame 
df["total"]=df["Python"]+df["DSA"]+df["ADBMS"]+df["Networking"]
print(df)

#Renaming a column
df.rename(columns={"Networking":"Net Tech"},inplace=True)
print(df)

#calculate average
df["Average"]=df[["Python","DSA","ADBMS","Net Tech"]].mean(axis=1)
print(df)

#delete a column
df.drop(columns=["total"],inplace=True)
print(df)