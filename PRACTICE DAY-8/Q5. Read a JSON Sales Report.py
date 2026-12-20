import json
import os
def read_sales():
    path = os.path.join(os.path.dirname(__file__), "sales.json")
    with open(path, "r") as f:
        return json.load(f)
try:
    sales = read_sales()
    print("Total:", sum(sales))
except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("Invalid JSON")
finally:
    print("Done")