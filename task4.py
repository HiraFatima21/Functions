def circle(radius):
    area = 3.14 * radius * radius
    circumference = 2 * 3.14 * radius
    return area, circumference

area, circumference = circle(5) 
print("Area:", area)
print("Circumference:", circumference)

