class MovingAverage:
    def __init__(self, k):
        self.k = k
        self.readings = []
        self.total = 0
    def add(self, value):
        self.readings.append(value)
        self.total += value
        if len(self.readings) > self.k:
            self.total -= self.readings.pop(0)

        return self.total / len(self.readings)
k = 3
readings = [4, 8, 3, 10, 2]
obj = MovingAverage(k)
result = []
for value in readings:
    result.append(f"{obj.add(value):.2f}")
print(result)