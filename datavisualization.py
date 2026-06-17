import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("SampleSuperstore.csv", encoding="latin1")

print(df.head())

# Sales by category
category = df.groupby("Category")["Sales"].sum()

category.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()

# Profit distribution
sns.histplot(df["Profit"])

plt.title("Profit Distribution")

plt.show()