# It is used to define a method that doesn't operate on an instance of class (i.e., it doesn't use self). Static methods are called on class itself, not on an instance of class.

class MathOperations:
    @staticmethod
    def add(x, y):
        return x + y
    
res = MathOperations.add(5, 10)  
print(res)  # Outputs: 15