import pandas as pd
df = pd.read_csv("sales.csv")
print(df)

#Calculate Revenue For Each Order
df["Revenue"] = df["Quantity"] * df["Price"]
print(df)

#Create Category based on Price
df["Price_Category"] = df["Price"].apply (
    lambda x:"Premium" if x > 100
    else "Medium" if x >= 30
    else "Budget"
)
print(df[["Product","Price","Price_Category"]])

#Calculate discount and discounted Price with 
#10% discount on all Products
df["Discount"] = df["Price"] * 0.10
df["Discounted Price"] = df["Price"] - df["Discount"]
print(df[["Product","Price","Discount","Discounted Price"]])

#Apply Category wise Discount
#Electronics 10%
#Furniture 15%
#Office supplies 15%
#Stationary 8%
disc_rates = {
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies": 0.15,
    "Stationary": 0.08
}
df["Discount_Rate"] = df["Category"].map(disc_rates)
df["Final Price"] = (df["Price"] * (1-df["Discount_Rate"]))
print(df[["Product","Category","Price","Discount_Rate","Final Price"]])

#Calculate Revenue Category Wise
cat_rev = df.groupby("Category")["Revenue"].sum()
print(cat_rev)

#Calculate total Quantities by Category
quant_cat = df.groupby("Category")["Quantity"].sum()
print(quant_cat)

#Calculate multiple Aggregate Values
category_report = df.groupby("Category").agg(
    Total_ord = ("OrderID","count"),
    Total_qty = ("Quantity","sum"),
    Total_rev = ("Revenue","sum"),
    Avg_order_revenue = ("Revenue","mean"),
    Avg_Unit_Price = ("Price","mean")
)
print(category_report.round(2))

#Overall sales Summary
print("Total Revenue: ",df["Revenue"].sum())
print("Total Quantity Sold: ",df["Quantity"].sum())
print("Average Revenue Per Order: ",df["Revenue"].mean())
print("Highest Order Revenue: ",df["Revenue"].max())
print("Lowest Order Revenue: ",df["Revenue"].min())
print("Total Orders: ",df["OrderID"].count())