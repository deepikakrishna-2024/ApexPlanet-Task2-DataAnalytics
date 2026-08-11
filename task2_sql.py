import pandas as pd
import sqlite3

# Read cleaned dataset
df = pd.read_excel("Cleaned_Dataset.xlsx")

# Create SQLite database
conn = sqlite3.connect("sales.db")

# Store data in SQL table
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database created successfully")
#Total Sales
query = """
SELECT SUM(Total_Sales) AS TotalSales
FROM sales;
"""
result = pd.read_sql(query, conn)
print(result)

#Top 5 Products
query = """
SELECT Product,
COUNT(*) AS TotalOrders
FROM sales
GROUP BY Product
ORDER BY TotalOrders DESC
LIMIT 5;
"""
result = pd.read_sql(query, conn)
print(result)

#Category-wise Sales
query = """
SELECT Category,
SUM(Total_Sales) AS Sales
FROM sales
GROUP BY Category;
"""
result = pd.read_sql(query, conn)
print(result)

#City-wise Sales
query = """
SELECT City,
SUM(Total_Sales) AS Sales
FROM sales
GROUP BY City;
"""
result = pd.read_sql(query, conn)
print(result)

#Average Sales
query = """
SELECT AVG(Total_Sales) AS AverageSales
FROM sales;
"""

result = pd.read_sql(query, conn)
print(result)

conn.close()