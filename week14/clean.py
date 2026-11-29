# ISM2411 Lab 14 - Clean a Messy Sales CSV
# Run with: python3 clean.py
#
# REFLECTION
# 1. Which cleaning decision (drop, fill, or flag) is most ambiguous?
#    Filling. Filling a missing quantity_sold with the average (5 units)
#    invents a number for an order we never actually saw, and that number
#    goes straight into revenue. Before doing this on real data I would want
#    to know why the value is missing (a system error, or a cancelled
#    order?) and whether the original order record could be looked up.
#
# 2. Would someone who did not know the dataset understand my decisions?
#    I went back through my comments and made sure each one says why, not
#    just what. For example, instead of only "drop 9999 rows", the comment
#    explains that 9999 is a placeholder and would inflate revenue, and the
#    negative prices are explained as returns so nobody deletes them later.
#
# 3. What did I notice after describe() that I did not expect?
#    The quantity_sold column. Its max was 9,999 and its standard deviation
#    (about 253) was far larger than its mean, while the median order was
#    only 3 units. Just 3 placeholder rows pushed the mean quantity to about
#    11.4; after dropping them it fell to about 5.1. A few bad values can
#    make an average misleading, so I should compare the mean with the
#    median before trusting it.

import pandas as pd

# ---------------------------------------------------------------------------
# Exercise 1 - Inspect
# ---------------------------------------------------------------------------
print("=== Exercise 1: Inspect ===")
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Data quality issues found:
# 1. Customer ID is missing in 362 of 4,800 rows (about 7.5%), and Region is
#    missing in 111 rows.
# 2. Unit Price is stored as text (object dtype) because of the "$" sign and
#    thousands commas (e.g. "$1,290.99"). It should be a float.
# 3. Quantity Sold is float64 instead of int because it has 94 missing values,
#    and it contains 9999, which is a placeholder, not a real order size.
# 4. Order Date is text in mixed formats: mostly 2025-01-01, but also
#    07/18/2025, "March 20 2025", and junk like "TBD", "unknown", 00/00/0000.
# 5. Order ID is missing in 31 rows and Order Date in 25 rows.
# 6. Column names have capitals and spaces, which are awkward in code.

# ---------------------------------------------------------------------------
# Exercise 2 - Standardize column names
# ---------------------------------------------------------------------------
print("\n=== Exercise 2: Standardize column names ===")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# ---------------------------------------------------------------------------
# Exercise 3 - Handle missing values
# ---------------------------------------------------------------------------
print("\n=== Exercise 3: Handle missing values ===")
print("Shape before:", df.shape)

# DROP: order_id and order_date identify an order. Without them we cannot
# tell which order a row is or when it happened, so these rows are dropped.
df = df.dropna(subset=["order_id", "order_date"])

# FILL: quantity_sold is numeric and only about 2% is missing, so filling with
# the column mean keeps those orders in the data. The mean is calculated
# without the 9999 placeholders (handled in Exercise 6), because a few of
# them would pull the average far above a real order size.
qty_mean = df.loc[df["quantity_sold"] != 9999, "quantity_sold"].mean()
df["quantity_sold"] = df["quantity_sold"].fillna(round(qty_mean))

# FLAG: region and customer_id are text, so there is no sensible average.
# The rest of the order is still useful (price, quantity, date), so instead of
# dropping these rows they are labeled "Unknown" and can be filtered later.
df["region"] = df["region"].fillna("Unknown")
df["customer_id"] = df["customer_id"].fillna("Unknown")

print("Shape after:", df.shape)
print(df.isnull().sum())

# ---------------------------------------------------------------------------
# Exercise 4 - Fix types
# ---------------------------------------------------------------------------
print("\n=== Exercise 4: Fix types ===")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isna().sum())
# These are the rows with junk ("TBD", "unknown", 00/00/0000) or a different
# format than the first row (07/18/2025, "March 20 2025"). They are kept so
# the price and quantity still count toward totals, but any analysis by date
# will skip them.

df["unit_price"] = (
    df["unit_price"].str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# ---------------------------------------------------------------------------
# Exercise 5 - Check duplicates
# ---------------------------------------------------------------------------
print("\n=== Exercise 5: Check duplicates ===")
print("Duplicate rows:", df.duplicated().sum())
# A row that is identical in every column is the same order entered twice,
# so keeping it would double count its revenue.
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# ---------------------------------------------------------------------------
# Exercise 6 - Describe
# ---------------------------------------------------------------------------
print("\n=== Exercise 6: Describe ===")
print(df.describe())

# Suspicious statistics:
# 1. quantity_sold max is 9,999 while the median is 3. Nobody orders 9,999
#    units of office supplies; 9999 is a placeholder someone typed when the
#    real quantity was unknown. It also makes revenue's max absurdly high.
# 2. unit_price and revenue have negative minimums. These are returns:
#    money refunded to customers. They are real transactions, so they stay.
# 3. quantity_sold has a minimum of 0. An order of zero units could be a
#    cancelled order; it adds $0 revenue, so it is kept but worth asking about.
# 4. revenue's mean (about $420) is about three times its median (about
#    $144). Part of that is the 9999 rows, but even without them the data is
#    skewed: most orders are cheap office supplies and paper, while a smaller
#    number of electronics and furniture orders cost hundreds or thousands of
#    dollars and pull the average up.

# Act on the clear error: drop the 9999 placeholder rows, since their revenue
# is fake and would distort every total and average.
print("Placeholder 9999 rows:", (df["quantity_sold"] == 9999).sum())
df = df[df["quantity_sold"] != 9999]
print("Shape after dropping placeholders:", df.shape)
print(df[["quantity_sold", "revenue"]].describe())

# ---------------------------------------------------------------------------
# Exercise 7 - Save
# ---------------------------------------------------------------------------
print("\n=== Exercise 7: Save ===")
df.to_csv("data/clean_sales.csv", index=False)

reloaded = pd.read_csv("data/clean_sales.csv")
reloaded.info()  # order_date comes back as text (object)

reloaded = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("order_date dtype with parse_dates:", reloaded["order_date"].dtype)
print("Final shape:", reloaded.shape)
