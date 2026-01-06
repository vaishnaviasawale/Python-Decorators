# https://www.geeksforgeeks.org/python/python-setattr-method/
# 
# Python setattr() method is used to assign the object attribute its value. The
# setattr() can also be used to initialize a new object attribute. Also,
# setattr() can be used to assign None to any object attribute.

# Syntax : setattr(obj, var, val)
# Parameters : 
# obj : Object whose which attribute is to be assigned.
# var : object attribute which has to be assigned.
# val : value with which variable is to be assigned.

class Animal:
    def __init__(self, name):
        self.name = name

obj = Animal("Dog")
print("Before setattr:", obj.name)  # Outputs: Dog
setattr(obj, 'name', 'Cat')  # Assigning new value to existing attribute
print("After setattr:", obj.name)   # Outputs: Cat
setattr(obj, 'age', 5)  # Creating a new attribute 'age'
print("New attribute age:", obj.age)  # Outputs: 5


# https://www.geeksforgeeks.org/python/python-getattr-method/

# The getattr() method in Python returns the value of a named attribute of an object. If the attribute is not found then it returns the default value provided. If no default is given and the attribute does not exist then it raises an AttributeError.

# Python getattr() Method Syntax
# Syntax : getattr(obj, key, def)

# Parameters:

# obj : The object whose attributes need to be processed.
# key : The attribute of object
# def : The default value that need to be printed in case attribute is not
# found.

# In the given example, getattr() is used to access both attributes and methods
# of an object dynamically. It provides flexibility in working with objects
# whose attributes or methods are not known in advance.

class Calculator:
    def add(self, a, b):
        return a + b

calc = Calculator()

# Accessing a method dynamically
operation = getattr(calc, "add")
result = operation(3, 5)
print(result)  # Outputs: 8

class GfG:
    name = "GeeksforGeeks"
    age = 24
obj = GfG()

print("The name is " + getattr(obj, 'name'))