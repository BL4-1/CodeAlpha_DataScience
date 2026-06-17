import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# Display first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Check null values
print(df.isnull().sum())

# Statistical summary
print(df.describe())

# Average scores
print("Average Math Score:", df['math score'].mean())
print("Average Reading Score:", df['reading score'].mean())
print("Average Writing Score:", df['writing score'].mean())

# Visualization
sns.histplot(df['math score'], kde=True)
plt.title("Math Score Distribution")
plt.show()

sns.boxplot(x='gender', y='math score', data=df)
plt.title("Gender vs Math Score")
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()