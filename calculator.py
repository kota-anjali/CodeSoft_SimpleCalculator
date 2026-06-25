print("---Simple Calculator---")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("\nChoose Operation")
print("+ for Addition")
print("- for Substraction")
print("* for Multiplication")
print("/ for Division")
operation = input("Enter operation: ")
if operation == "+":
    result = num1 + num2
    print("Result:", result)
elif operation == "-":
    result = num1 - num2
    print("Result:",result)
elif operation == "*":
    result = num1 * num2
    print("Result:",result)
elif operation == "/":
    result = num1 / num2
    print("Result:",result)
else:
    print("Invalid operation selected.")