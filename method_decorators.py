# Special decorators used for methods inside a class. They work like function decorators but handle the self parameter for instance methods.

def method_decorator(func):
    def wrapper(self, *args, **kwargs):
        print("Before method execution")
        res = func(self, *args, **kwargs)
        print("After method execution")
        return res
    return wrapper

class MyClass:
    @method_decorator
    def say_hello(self):
        print("Hello!")
obj = MyClass()
obj.say_hello()

# Outputs:
# Before method execution
# Hello!
# After method execution