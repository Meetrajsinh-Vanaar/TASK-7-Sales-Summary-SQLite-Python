import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Connect to SQLite database
conn = sqlite3.connect("sales_data.db")

# Step 2: Create sales table
create_table_query = """
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    quantity INTEGER,
    price REAL
)
"""

conn.execute(create_table_query)

# Step 3: Insert sample sales data
sales_data = [
    (1, "Laptop", 5, 50000),
    (2, "Mobile", 10, 20000),
    (3, "Headphones", 15, 2000),
    (4, "Keyboard", 8, 1500),
    (5, "Mouse", 12, 800),
    (6, "Laptop", 3, 50000),
    (7, "Mobile", 5, 20000),
    (8, "Headphones", 10, 2000)
]

conn.executemany(
    "INSERT OR IGNORE INTO sales (id, product, quantity, price) VALUES (?, ?, ?, ?)",
    sales_data
)

conn.commit()

# Step 4: SQL query to calculate total quantity and revenue
query = """
SELECT
    product,
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
"""

# Step 5: Load SQL results into pandas DataFrame
df = pd.read_sql_query(query, conn)

# Step 6: Print sales summary
print("\nSales Summary:")
print(df)

# Step 7: Create bar chart
df.plot(
    kind="bar",
    x="product",
    y="revenue",
    title="Revenue by Product"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

# Step 8: Save chart
plt.savefig("sales_chart.png")

# Step 9: Display chart
plt.show()

# Step 10: Close database connection
conn.close()