def compress(events):
    count = 1
    for i in range(1, len(events)):
        if events[i] == events[i - 1]:
            count += 1
        else:
            yield (events[i - 1], count)
            count = 1
    if events:
        yield (events[-1], count)
events = ["A", "A", "B", "A", "A", "A", "C"]
result = list(compress(events))
print(result)