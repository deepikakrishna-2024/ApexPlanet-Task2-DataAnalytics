import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
 
 #cleaned datasets
df = pd.read_excel("Cleaned_Dataset.xlsx")
df.to_csv("Cleaned_Dataset.csv", index=False)

print("First 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nDescriptive Statistics")
print(df.describe())

# Product Count

product_count = df["Product"].value_counts()

plt.figure(figsize=(8,5))
product_count.plot(kind="bar")

plt.title("Product Count")
plt.xlabel("Product")
plt.ylabel("Count")

plt.show()

#histogram      
plt.figure(figsize=(8,5))

plt.hist(df["Age"], bins=10)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

#piechart 
category = df["Category"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(category, labels=category.index, autopct="%1.1f%%")

plt.title("Category Distribution")

plt.show() 

#scatterplot

plt.figure(figsize=(8,5))

plt.scatter(df["Age"], df["Total_Sales"])

plt.title("Age vs Total Sales")
plt.xlabel("Age")
plt.ylabel("Total Sales")
plt.show()

#correlation matrix
print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))

#heatmap
plt.figure(figsize=(8,6))

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="Blues")

plt.title("Correlation Heatmap")

plt.show()
#Total Sales
print("\nTotal Sales")
print(df["Total_Sales"].sum())
#Average Sales
print("\nAverage Sales")
print(df["Total_Sales"].mean())
#Top Selling Product
print("\nTop Selling Products")
print(df["Product"].value_counts())
#Sales by Category
print("\nSales by Category")
print(df.groupby("Category")["Total_Sales"].sum())
#Sales by City
print("\nSales by City")
print(df.groupby("City")["Total_Sales"].sum())
#Highest Spending Customer
print("\nTop 10 Customers")
print(df.groupby("Customer_Name")["Total_Sales"].sum().sort_values(ascending=False).head(10))