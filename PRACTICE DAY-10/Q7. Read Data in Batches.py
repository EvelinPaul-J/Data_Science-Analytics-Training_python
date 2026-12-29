class BatchIterator:
    def __init__(self, items, k):
        self.items = items
        self.k = k
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index >= len(self.items):
            raise StopIteration
        batch = self.items[self.index:self.index + self.k]
        self.index += self.k
        return batch
items = [3, 6, 9, 12, 15]
for batch in BatchIterator(items, 2):
    print(batch)