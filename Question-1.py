#Classes and Objects in Python: Calculate the Area of a Circle
import math
class cse:
    def mech(self, r):
        area = math.pi * (r ** 2)
        return area
radius = float(input())
obj = cse()
result = obj.mech(radius)
print("Area of the circle:", result)