from reports.totals import calculate_totals
from reports.ranking import find_top_store
sales = [("B", 500), ("A", 300), ("B", -150), ("A", 50)]
totals = calculate_totals(sales)
store, amount = find_top_store(totals)
print("Top store:", store)
print("Net sales:", amount)