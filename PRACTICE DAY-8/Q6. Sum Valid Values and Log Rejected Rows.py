import os
total = 0
rejected = 0
path = os.path.join(os.path.dirname(__file__), "values.txt")
error_path = os.path.join(os.path.dirname(__file__), "errors.log")
with open(path, "r") as f:
    for i, line in enumerate(f, 1):
        try:
            total += int(line.strip())
        except ValueError:
            rejected += 1
            with open(error_path, "a") as log:
                log.write(str(i) + "\n")
print("Total: {}, Rejected: {}".format(total, rejected))