def calculate_totals(sales):
    totals = {}
    for store, amount in sales:
        totals[store] = totals.get(store, 0) + amount
    return totals