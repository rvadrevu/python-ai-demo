class Employee:

    def __init__(self, name, salary):
        self.name=name
        self.salary=salary

    def calc_bonus(self):
        return self.salary * 0.10

emp1 = Employee("Mohan", 80000)

emp2 = Employee("Fatima", 95000)

print(emp1.name, emp1.salary)

print(f"{emp1.name}'s Bonus : {emp1.calc_bonus()}")
print(f"{emp2.name}'s Bonus : {emp2.calc_bonus()}")
