# === Imports ===
import pandas as pd
import matplotlib.pyplot as plt

# === Load dataset (CSV must be in the same folder as this script) ===
df_sales = pd.read_csv("retail_sales_dataset.csv")

# Convert Date column to datetime
df_sales['Date'] = pd.to_datetime(df_sales['Date'])

# === Weekly Revenue Trend ===
weekly_revenue = df_sales.groupby(df_sales['Date'].dt.to_period('W'))['Total Amount'].sum()
weekly_revenue.index = weekly_revenue.index.to_timestamp()

# === Plot ===
plt.figure(figsize=(10, 6))
plt.plot(weekly_revenue.index, weekly_revenue.values, marker='o', linewidth=2)
plt.title("Weekly Revenue Over Time", fontsize=14)
plt.xlabel("Week", fontsize=12)
plt.ylabel("Revenue", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()

