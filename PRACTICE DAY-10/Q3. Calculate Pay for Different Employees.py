from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def pay(self):
        pass
class SalariedEmployee(Employee):
    def pay(self):
        return 25000
class HourlyEmployee(Employee):
    def pay(self):
        return 80 * 200
employees = [SalariedEmployee(), HourlyEmployee()]
names = ["Ravi", "Anu"]
total = 0
for i in range(len(employees)):
    amount = employees[i].pay()
    print(names[i] + ":", amount)
    total += amount
print("Total:", total)