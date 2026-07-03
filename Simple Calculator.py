num1 = float(input("Enter first number: "))
calculation = input("Enter Operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if calculation == "+":
    print(num1 + num2)
elif calculation == "-":
    print(num1 - num2)
elif calculation == "*":
    print(num1 * num2)
elif calculation == "/":
    print(num1 / num2)
else:
    print("Invalid calculation!")