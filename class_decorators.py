# Class decorators are used to modify or enhance behavior of a class. Like function decorators, class decorators are applied to class definition. They work by taking class as an argument and returning a modified version of class.

# Example: This code demonstrates a class decorator that adds a class_name
# attribute to a class, storing class’s name.

def fun(cls):
    cls.class_name = cls.__name__
    return cls

@fun
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 30)
print(Person.class_name)  # Outputs: Person

# CHECK THIS