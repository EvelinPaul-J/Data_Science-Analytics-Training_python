class AlertTracker:
    def __init__(self, threshold):
        self.__threshold = threshold
    def longest(self, readings, high):
        count = 0
        maximum = 0
        for value in readings:
            if high and value > self.__threshold:
                count += 1
            elif not high and value < self.__threshold:
                count += 1
            else:
                count = 0
            maximum = max(maximum, count)
        return maximum
readings = [12, 14, 10, 8, 7, 6, 11]
a = AlertTracker(10)
print("HighAlert:", a.longest(readings, True))
print("LowAlert:", a.longest(readings, False))