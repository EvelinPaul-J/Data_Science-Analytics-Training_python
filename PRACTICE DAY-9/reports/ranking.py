def find_top_store(totals):
    return sorted(totals.items(), key=lambda x: (-x[1], x[0]))[0]