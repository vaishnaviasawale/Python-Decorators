# Closure
def outer_function(msg):
    message = msg

    def inner_function():
        print(message)

    return inner_function

closure = outer_function("Hello World")
closure()  # Outputs: Hello World

# Closure again

def add_nums(x):
    def inner(y):
        return x + y
    return inner

add_five = add_nums(5)
result = add_five(10)  # result is 15
print(result)  # Outputs: 15

# Decorator
def simple_decorator(func):
    def wrapper():
        print("Before the function call.")
        func()
        print("After the function call.")
    return wrapper

@simple_decorator
def say_hello():
    print("Hello!")

say_hello()
# Outputs:
# Before the function call.
# Hello!
# After the function call.

# Decorators with closure
def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"Function '{func.__name__}' has been called {wrapper.calls} times.")
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def greet(name):
    print(f"Hello, {name}!")            

greet("Alice")
greet("Bob")
# Outputs:
# Function 'greet' has been called 1 times.
# Hello, Alice!
# Function 'greet' has been called 2 times.
# Hello, Bob!
