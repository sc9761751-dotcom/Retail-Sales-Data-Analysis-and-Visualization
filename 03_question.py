
# === Imports ===
import pandas as pd
import matplotlib.pyplot as plt

# === Load dataset (replace with actual file if needed) ===
df_sales = pd.read_csv("retail_sales_dataset.csv")

# === Top 5 Customers ===
top_customers = df_sales.groupby('Customer ID')['Total Amount'].sum().nlargest(5)

plt.figure(figsize=(8,6))
top_customers.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Top 5 Customers by Spending", fontsize=14)
plt.xlabel("Customer ID", fontsize=12)
plt.ylabel("Total Spending", fontsize=12)
plt.grid(axis='y', linestyle="--", alpha=0.6)
plt.show()
