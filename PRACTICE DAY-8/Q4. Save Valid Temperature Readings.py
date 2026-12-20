import os
class RangeError(Exception):
    pass
text = 0
range_error = 0
valid = []
path = os.path.join(os.path.dirname(__file__), "sensor.txt")
with open(path, "r") as f:
    for line in f:
        try:
            n = float(line.strip())
            if n < -40 or n > 125:
                raise RangeError
            valid.append(line.strip())
        except ValueError:
            text += 1
        except RangeError:
            range_error += 1
clean_path = os.path.join(os.path.dirname(__file__), "clean.txt")
with open(clean_path, "w") as f:
    for n in valid:
        f.write(n + "\n")
print("Text={}, Range={}".format(text, range_error))