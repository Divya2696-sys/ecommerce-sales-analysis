import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("sales_data.csv")

print("Dataset:")
print(data)

# Total revenue by product
product_revenue = data.groupby("Product")["Revenue"].sum()
print("\nRevenue by Product:")
print(product_revenue)

# Plot product revenue
product_revenue.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.show()