class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks
    def display(self):
        avg = sum(self.marks) / len(self.marks)
        print(self.name + ":", round(avg, 1))
s = Student("Meena", [72, 90, 84])
s.display()