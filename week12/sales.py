# Self-Assessment Questions
# 1. Python is able to repeat the calculations every time an input or even code line is changed. Excel requires 
# the user's input to be changed and then user must click manually for tables to be recalculated. Personally,
# I find excel to make visualization of data better but python is better for calculations and manipulation of data. 
# 2. Append is a good way to keep track of inventory. It is important for a business to know what is in stock and 
# consequently, when they should restock. It allows user to add new changes in stock without overwriting the previous,
# creating a log of changes. 
import csv
from datetime import datetime

# Exercise 1 and 2 
print(f"\n Exercise 1 and 2 \n")
with open("data/sales.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# Exercise 3 
print(f"\n Exercise 3 \n")
with open("data/sales.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("Header:", header)
    for row in reader:
        print(row)

# Exercise 4 
print(f"\n Exercise 4 \n")
total = 0
with open("data/sales.csv") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        price = float(row[1])
        qty = int(row[2])
        line = price * qty
        total += line
        print(f"{row[0]}: {qty} units x ${price:.2f} = ${line:.2f}")
print(f"Total revenue: ${total:.2f}")

# Exercise 5 
print(f"\n Exercise 5 \n")
count = 0
written = 0
with open ("data/sales.csv") as f, open("data/cleaned.csv", "w", newline="") as out:
    reader = csv.reader(f)
    writer = csv.writer(out)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for row in reader: 
        count += 1
        line = float(row[1]) * int(row[2])
        if line > 100:
            writer.writerow([row[0], row[1], row[2], f"{line:.2f}"])
            written += 1
print(f"Written {written} of {count} rows")

# Exercise 6
print(f"\n Exercise 6 \n")
total2 = 0
with open("data/sales.csv") as f:
    for row in csv.DictReader(f):
       total2 += float(row["price"]) * int(row["quantity"])
print(f"DictReader total revenue: ${total2:.2f}")

# Exercise 7
print(f"\n Exercise 7 \n")
summary = {}
with open("data/sales.csv") as f:
    for row in csv.DictReader(f):
        name = row["product"]
        summary[name] = summary.get(name, 0) + float(row["price"]) * int(row["quantity"])
for name in sorted(summary):
    print(f"{name}: ${summary[name]:.2f}")
# Exercise 8
with open("data/run_log.txt", "a") as log:
    log.write(f"{datetime.now()} - total revenue: ${total:.2f}\n")

       