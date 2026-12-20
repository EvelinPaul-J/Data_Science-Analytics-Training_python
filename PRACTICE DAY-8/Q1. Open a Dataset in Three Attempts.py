import os
for i in range(3):
    try:
        name = input("Enter file name: ")
        path = os.path.join(os.path.dirname(__file__), name)
        with open(path, "r") as f:
            count = 0
            print("File Data:")
            for line in f:
                if line.strip():
                    print(line.strip())
                    count += 1
        print("Rows:", count)
        break
    except FileNotFoundError:
        print("File not found")
else:
    print("Limit reached")