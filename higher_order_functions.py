# https://www.geeksforgeeks.org/python/decorators-in-python/

# Taking functions as arguments: A higher-order function can accept other functions as parameters.
# Returning functions: A higher-order function can return a new function that
# can be called later.

def fun(f, x):
    return f(x)

def square(x):
    return x * x

res = fun(square, 5)
print(res)  # Outputs: 25

