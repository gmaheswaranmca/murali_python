import math

# 1) sqrt(a^2 + b^3 + c^4)
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
res1 = math.sqrt(a**2 + b**3 + c**4)
print("Result 1:", res1)

# 2) (sin x + tan x) / cos(x)
x = float(input("Enter x (in radians): "))
res2 = (math.sin(x) + math.tan(x)) / math.cos(x)
print("Result 2:", res2)

# 3) 3 + y * e^(2y) + 6y
y = float(input("Enter y: "))
res3 = 3 + y * math.exp(2 * y) + 6 * y
print("Result 3:", res3)