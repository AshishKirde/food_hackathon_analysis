import pandas as pd

# Load dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

# Convert order_date to datetime (important!)
df["order_date"] = pd.to_datetime(df["order_date"], format="%d-%m-%Y")

print("Dataset loaded successfully")
print(df.head())

# Monthly order count
orders_over_time = df.groupby(df["order_date"].dt.to_period("M")).size()

print("\n Order trends over time:")
print(orders_over_time)
# Orders per user
orders_per_user = df.groupby("user_id").size()

# Average spend per user
avg_spend_per_user = df.groupby("user_id")["total_amount"].mean()

print("\n User behavior patterns:")
print("Average orders per user:", orders_per_user.mean())
print("Average spend per user (sample):")
print(avg_spend_per_user.head())

city_revenue = (
    df.groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n🏙 City-wise revenue:")
print(city_revenue)

cuisine_performance = (
    df.groupby("cuisine")["total_amount"]
    .agg(order_count="count", avg_order_value="mean", total_revenue="sum")
    .sort_values(by="total_revenue", ascending=False)
)

print("\n🍽 Cuisine-wise performance:")
print(cuisine_performance)

membership_analysis = (
    df.groupby("membership")["total_amount"]
    .agg(
        total_orders="count",
        avg_order_value="mean",
        total_revenue="sum"
    )
)

print("\n Membership impact:")
print(membership_analysis)

monthly_revenue = (
    df.groupby(df["order_date"].dt.to_period("M"))["total_amount"]
    .sum()
)

print("\n Monthly revenue & seasonality:")
print(monthly_revenue)

