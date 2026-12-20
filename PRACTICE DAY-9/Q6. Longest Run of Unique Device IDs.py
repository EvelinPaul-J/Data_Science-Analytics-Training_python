class DeviceLog:
    def __init__(self, IDS):
        self.IDS = IDS
    def longest_unique(self):
        seen = {}
        start = 0
        longest = 0
        for i, value in enumerate(self.IDS):
            if value in seen and seen[value] >= start:
                start = seen[value] + 1
            seen[value] = i
            longest = max(longest, i - start + 1)
        return longest
IDS = ["A", "B", "C", "B", "D", "A", "D"]
obj = DeviceLog(IDS)
print(obj.longest_unique())