
# === Imports ===
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# === Load dataset (replace with actual file if needed) ===
df_sales = pd.read_csv("retail_sales_dataset.csv")

# === Calculate AOV ===
aov_per_customer = df_sales.groupby('Customer ID').apply(
    lambda x: x['Total Amount'].sum() / len(x)
).sort_values(ascending=False)

# === Boxplot to Detect Outliers ===
plt.figure(figsize=(8,6))
sns.boxplot(x=aov_per_customer.values)
plt.title("Distribution of Average Order Value (AOV) per Customer", fontsize=14)
plt.xlabel("AOV", fontsize=12)
plt.show()

# === Print Customers with High AOV ===
print("Customers with unusually high AOVs:")
print(aov_per_customer[aov_per_customer > aov_per_customer.mean() + 2*aov_per_customer.std()])

