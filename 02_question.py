# === Imports ===
import pandas as pd
import matplotlib.pyplot as plt

# === Load dataset (replace with actual file if needed) ===
df_sales = pd.read_csv("retail_sales_dataset.csv")

# Example dataset for testing
data = {
    "Product Category": ["Electronics", "Clothing", "Groceries", "Electronics", "Clothing"],
    "Total Amount": [1200, 500, 300, 800, 400]
}
df_sales = pd.DataFrame(data)

# === Category Revenue ===
category_revenue = df_sales.groupby('Product Category')['Total Amount'].sum().sort_values(ascending=False)

# === Plot Bar Chart ===
plt.figure(figsize=(8, 5))
category_revenue.plot(kind='bar', color='skyblue', edgecolor='black')

plt.title("Revenue by Product Category", fontsize=14)
plt.xlabel("Product Category", fontsize=12)
plt.ylabel("Total Revenue", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()