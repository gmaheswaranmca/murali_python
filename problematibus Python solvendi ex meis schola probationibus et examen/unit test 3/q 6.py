#to write a python program to find surface area and volume of sphere 
import math

r = float(input("Enter the radius of the sphere: "))

surface_area = 4 * math.pi * (r ** 2)
volume = (4 / 3) * math.pi * (r ** 3)

print(f"Surface Area: {surface_area:.2f}")
print(f"Volume: {volume:.2f}")