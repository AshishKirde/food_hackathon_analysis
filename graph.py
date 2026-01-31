import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# Load Dataset
# ==============================
df = pd.read_csv("final_food_delivery_dataset.csv")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"], format="%d-%m-%Y")

# ==============================
# 1️⃣ Order Trends Over Time
# ==============================
orders_over_time = df.groupby(df["order_date"].dt.to_period("M")).size()

orders_over_time.plot(kind="line", marker="o")
plt.title("Order Trends Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 2️⃣ City-wise Total Revenue
# ==============================
city_revenue = df.groupby("city")["total_amount"].sum().sort_values(ascending=False)

city_revenue.plot(kind="bar")
plt.title("City-wise Total Revenue")
plt.xlabel("City")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 3️⃣ Cuisine-wise Average Order Value
# ==============================
cuisine_aov = df.groupby("cuisine")["total_amount"].mean().sort_values(ascending=False)

cuisine_aov.plot(kind="bar")
plt.title("Cuisine-wise Average Order Value")
plt.xlabel("Cuisine")
plt.ylabel("Average Order Value")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 4️⃣ Membership Revenue Contribution
# ==============================
membership_revenue = df.groupby("membership")["total_amount"].sum()

membership_revenue.plot(kind="pie", autopct="%1.1f%%")
plt.title("Revenue Contribution by Membership")
plt.ylabel("")
plt.tight_layout()
plt.show()

# ==============================
# 5️⃣ City-wise Revenue by Membership
# ==============================
city_membership_revenue = (
    df.groupby(["city", "membership"])["total_amount"]
    .sum()
    .unstack()
)

city_membership_revenue.plot(kind="bar", stacked=True)
plt.title("City-wise Revenue Split (Gold vs Regular)")
plt.xlabel("City")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 6️⃣ Cuisine-wise Order Count
# ==============================
cuisine_orders = df["cuisine"].value_counts()

cuisine_orders.plot(kind="bar")
plt.title("Cuisine Popularity by Order Count")
plt.xlabel("Cuisine")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==============================
# 7️⃣ Revenue by Rating
# ==============================
rating_revenue = df.groupby("rating")["total_amount"].sum()

rating_revenue.plot(kind="bar")
plt.title("Revenue by Restaurant Rating")
plt.xlabel("Rating")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

# ==============================
# 8️⃣ Monthly Revenue Trend (Seasonality)
# ==============================
monthly_revenue = df.groupby(
    df["order_date"].dt.to_period("M")
)["total_amount"].sum()

monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
