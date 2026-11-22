import math

def triangle_area(a,b,c):
    s = (a+b+c)/2
    area = math.sqrt(s * (s-a)*(s-b)*(s-c))
    return area

value1 = triangle_area(3,4,5)
value2 = triangle_area(5,12,13)
value3 = triangle_area(7,24,25)

print(f'Area of t1 is {value1}')
print(f'Area of t2 is {value2}')
print(f'Area of t3 is {value3}')