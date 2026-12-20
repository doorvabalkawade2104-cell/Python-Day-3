import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("coffee_sales.csv", parse_dates=["date"])

by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
by_weekday = df.groupby("weekday")["revenue"].mean().reindex(
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

fig, ax = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Coffee Shop Toy Case Study (2025)", fontsize=14)

ax[0, 0].plot(df["date"], df["revenue"], alpha=0.3, label="Daily")
ax[0, 0].plot(df["date"], df["rolling_7d"], color="red", label="7-day avg")
ax[0, 0].set_title("Revenue over time")
ax[0, 0].legend()

ax[0, 1].bar(by_product.index, by_product.values, color="saddlebrown")
ax[0, 1].set_title("Total revenue by product")

ax[1, 0].bar(by_weekday.index.str[:3], by_weekday.values, color="teal")
ax[1, 0].set_title("Avg revenue by weekday")

ax[1, 1].hist(df["units"], bins=20, color="orange", edgecolor="black")
ax[1, 1].set_title("Units sold per day")

for a in ax.flat:
    a.tick_params(axis="x", rotation=30)

plt.tight_layout()
plt.savefig("toy_case_study.png", dpi=120)
plt.show()