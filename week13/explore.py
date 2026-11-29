"""
ISM2411 Lab 13 - First DataFrame - Retail Sales Explorer
Run with: python3 explore.py

REFLECTION
1. What does a boolean filter do?
   It checks every row against a condition (for example, region == "South"),
   which produces a True/False value for each row. pandas then keeps only the
   rows marked True and drops the rest.

2. df["revenue"] vs df[["revenue"]]?
   df["revenue"] (single brackets) returns a Series: one column of values.
   df[["revenue"]] (double brackets, a list of column names) returns a
   DataFrame that happens to have one column. It matters because they have
   different methods and print differently, and some functions expect a
   table (DataFrame) rather than a single column (Series). For example,
   adding more columns or saving a table works on a DataFrame.

3. Why pandas instead of Excel for this task?
   Reproducibility: the whole analysis is a script I can re-run on next
   month's file in seconds, with the same steps every time. In Excel, the
   same work means repeating manual clicks (sorting, filtering, formulas),
   which is slow and easy to get wrong.
"""

import pandas as pd

# Exercise 1 - Load it
print("=== Exercise 1: Load it ===")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# Exercise 2 - Filter by region
print("\n=== Exercise 2: Filter by region ===")
south = df[df["region"] == "South"]
print("South orders:", len(south))
print(south.head())

# Exercise 3 - Top 5 by revenue
print("\n=== Exercise 3: Top 5 by revenue ===")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

# Exercise 4 - Two-condition filter
print("\n=== Exercise 4: South orders over $1,000 ===")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("South orders with revenue > 1000:", len(big_south))
print(big_south.head())

# Exercise 5 - New column
print("\n=== Exercise 5: New per_unit column ===")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per_unit:", df["per_unit"].mean())

# Exercise 6 - Unique values
print("\n=== Exercise 6: Unique regions ===")
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7 - Select columns
print("\n=== Exercise 7: Select columns ===")
subset = df[["region", "product", "revenue"]]
print("Subset shape:", subset.shape)

# Exercise 8 - Save
print("\n=== Exercise 8: Save ===")
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")
