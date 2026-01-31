import pandas as pd

# Load dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

# Filter Gold members in top revenue city (Bangalore)
gold_bangalore_orders = df[(df['membership'] == 'Gold') & (df['city'] == 'Bangalore')]

# Count the orders
total_gold_bangalore_orders = gold_bangalore_orders.shape[0]

print("Total orders by Gold members in Bangalore:", total_gold_bangalore_orders)
