import math

def leastcm(a, b):
    if a <= 0 or b <= 0:
        print("Only positive integers are allowed.")
        return None
    return abs(a * b) // math.gcd(a, b)

a = int(input("Enter a value for a: "))
b = int(input("Enter a value for b: "))

result = leastcm(a, b)
if result:
    print(f"The LCM of {a} and {b} is {result}")
