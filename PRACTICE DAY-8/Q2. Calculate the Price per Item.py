import os
try:
    path = os.path.join(os.path.dirname(__file__), "sales.csv")
    with open(path, "r") as f:
        amount, items = f.readline().strip().split(",")
    price = float(amount) / int(items)
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Price: {:.2f}".format(price))