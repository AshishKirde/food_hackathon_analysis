import pandas as pd

# Load the dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

# Filter orders where restaurant rating >= 4.5
high_rating_orders = df[df['rating'] >= 4.5]

# Count the number of such orders
total_high_rating_orders = high_rating_orders.shape[0]

print("Total orders with rating >= 4.5:", total_high_rating_orders)
