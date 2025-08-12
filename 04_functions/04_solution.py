# Find stats of a circle i.e circumference and area

import math

def circle_stats(radius):
    circumference = 2 * math.pi * radius
    area = math.pi * radius ** 2
    return circumference, area

radius = 6
# result = circle_stats(radius)
a, c = circle_stats(radius)
# print(f"For radius {radius} the circumference of the circle is {result[0]} and the area is {result[1]}")
print(f"For radius {radius} the circumference of the circle is {c:.2f} and the area is {a:.2f}")