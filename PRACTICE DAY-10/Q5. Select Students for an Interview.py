students = [("Anu", 70, 80), ("Dev", 90, 75),("Raj", 69, 95), ("Ira", 85, 90)]
selected = filter(lambda x: x[1] >= 70 and x[2] >= 80, students)
names = list(map(lambda x: x[0], selected))
print(names)