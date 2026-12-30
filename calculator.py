import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def power(a, b):
    return a ** b

def sqrt(a):
    if a < 0:
        return "Error: Cannot take square root of negative number"
    return math.sqrt(a)

def sin_deg(angle):
    return math.sin(math.radians(angle))

def cos_deg(angle):
    return math.cos(math.radians(angle))

print("Scientific Calculator v0.2")
print("5 + 3 =", add(5, 3))
print("5 - 3 =", subtract(5, 3))
print("5 * 3 =", multiply(5, 3))
print("5 / 3 =", divide(5, 3))
print("2 ^ 3 =", power(2, 3))
print("sqrt(16) =", sqrt(16))
print("sin(30°) =", round(sin_deg(30), 2))
print("cos(60°) =", round(cos_deg(60), 2))