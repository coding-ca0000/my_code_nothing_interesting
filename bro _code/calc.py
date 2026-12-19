operation = str(input("operation>"))
#opretions are + - * / 
num1 = float(input("number 1>"))
num2 = float(input("number 2>"))
if operation == "+":
    print(round(num1 + num2, 2))
elif operation == "-":
    print(round(num1 - num2, 2))
elif operation == "*":
    print(round(num1 * num2, 2))
elif operation == "/":
    print(round(num1 / num2, 2))
else:
    print("invalid input")