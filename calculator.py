num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

num1 = float(num1)
num2 = float(num2)

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2


print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")

if num2 != 0:
    division = num1 / num2
    print(f"Division: {division}")
else:
    print("Cannot divide by zero!")