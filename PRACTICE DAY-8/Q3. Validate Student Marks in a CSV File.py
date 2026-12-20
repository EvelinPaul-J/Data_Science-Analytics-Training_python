import os
path = os.path.join(os.path.dirname(__file__), "marks.csv")
with open(path, "r") as f:
    for line in f:
        try:
            data = line.strip().split(",")
            name = data[0]
            marks = list(map(int, data[1:]))
            if len(marks) != 5 or any(x < 0 or x > 100 for x in marks):
                raise ValueError
            print(name + ":", sum(marks) / 5)
        except ValueError:
            print(name + ": Invalid marks")