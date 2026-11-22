import math


def area(a, b, c):
    s = (a + b + c) / 2
    total_area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return total_area


print(area(3, 4, 5))
