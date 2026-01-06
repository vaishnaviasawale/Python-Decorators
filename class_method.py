# It is used to define a method that operates on class itself (i.e., it uses cls). Class methods can access and modify class state that applies across all instances of class.

class Employee:
    raise_amount = 1.05  # Class variable

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        name, salary = emp_str.split('-')
        return cls(name, float(salary))

    def apply_raise(self):
        self.salary = int(self.salary * self.raise_amount)

# Using the class method to set raise amount
Employee.set_raise_amount(1.10)
emp1 = Employee("John", 50000)
emp1.apply_raise()
print(emp1.salary)  # Outputs: 55000
# Using the class method as an alternative constructor
emp_str = "Jane-60000"
emp2 = Employee.from_string(emp_str)
print(emp2.name)    # Outputs: Jane
print(emp2.salary)  # Outputs: 60000.0