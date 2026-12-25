a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print(f"Larger: {a}")
elif b > a:
    print(f"Larger: {b}")
else:
    print("Both numbers are equal")