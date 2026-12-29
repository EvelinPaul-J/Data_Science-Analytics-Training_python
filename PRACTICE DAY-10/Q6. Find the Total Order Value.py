from functools import reduce
orders = [(50, 3), (20, 0), (-5, 4), (12, 5)]
valid = filter(lambda x: x[0] > 0 and x[1] > 0, orders)
values = list(map(lambda x: x[0] * x[1], valid))
total = reduce(lambda a, b: a + b, values, 0)
print(total)