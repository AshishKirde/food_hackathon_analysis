import pandas as pd
import sqlite3

# -----------------------------
# Step 1: Load orders.csv
# -----------------------------
orders = pd.read_csv("orders.csv")

# -----------------------------
# Step 2: Load users.json
# -----------------------------
users = pd.read_json("users.json")

# -----------------------------
# Step 3: Load restaurants.sql
# -----------------------------
conn = sqlite3.connect("restaurants.db")

with open("restaurants.sql", "r") as file:
    sql_script = file.read()

conn.executescript(sql_script)

restaurants = pd.read_sql_query(
    "SELECT * FROM restaurants",
    conn
)

# -----------------------------
# Step 4: Merge datasets
# -----------------------------
orders_users = pd.merge(
    orders,
    users,
    on="user_id",
    how="left"
)

final_df = pd.merge(
    orders_users,
    restaurants,
    on="restaurant_id",
    how="left"
)

# -----------------------------
# Step 5: Save final dataset
# -----------------------------
final_df.to_csv(
    "final_food_delivery_dataset.csv",
    index=False
)

print(" final_food_delivery_dataset.csv created successfully!")
