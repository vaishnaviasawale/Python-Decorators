# It is used to define a method as a property, which allows you to access it
# like an attribute. This is useful for encapsulating implementation of a
# method while still providing a simple interface.

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value

    @radius.deleter
    def radius(self):
        del self._radius

    @property
    def area(self):
        import math
        return math.pi * (self._radius ** 2)
    
c = Circle(5)
print(c.radius)  # Outputs: 5
print(c.area)    # Outputs: 78.53981633974483   

# If this was a rectangle area instead, changing a side length, would
# automatically change the area as well.
c.radius = 10
print(c.radius)  # Outputs: 10
print(c.area)    # Outputs: 314.1592653589793
    
del c.radius
# print(c.radius)  # This would raise an AttributeError since radius is deleted