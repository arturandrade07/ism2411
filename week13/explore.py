# ISM2411 Lab 13 - First DataFrame - Retail Sales Explorer
# Run with: python3 explore.py
#
# REFLECTION
# 1. What does a boolean filter do?
#    It checks every row against a condition (for example, region == "South"),
#    which gives a True or False for each row. pandas then keeps only the rows
#    that are True and leaves out the rest.
#
# 2. What is the difference between df["revenue"] and df[["revenue"]]?
#    df["revenue"] (single brackets) returns a Series: a single column of
#    values with an index. df[["revenue"]] (a list inside the brackets)
#    returns a DataFrame that happens to have one column. It matters because
#    they print differently and have different methods (a DataFrame has
#    .columns, a Series does not), and when I want several columns, like
#    df[["region", "product", "revenue"]], only the list form works.
#
# 3. Why use pandas instead of Excel for this task?
#    Reproducibility: the whole analysis is a script I can re-run on next
#    month's file in seconds, with exactly the same steps every time. In
#    Excel I would repeat the sorting and filtering by hand, which is slow
#    and easy to get wrong, and it gets harder as the file grows.

import os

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

# Confirm the file exists and the header row looks right
print("File exists:", os.path.exists("data/explored.csv"))
with open("data/explored.csv") as f:
    print("Header row:", f.readline().strip())
