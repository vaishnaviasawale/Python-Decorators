# Chaining decorators means applying multiple decorators to same function. Each
# decorator wraps function in sequence, adding layered behavior.

def decor1(func):
    def inner():
        x = func()
        return x * x
    
    return inner

def decor(func):
    def inner():
        x = func()
        return 2 * x
    
    return inner

@decor1
@decor
def num(): 
    return 10

@decor
@decor1
def num2():
    return 10

print(num())  # Outputs: 400
print(num2())   # Outputs: 200