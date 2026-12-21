symbol = input("Enter a symbol: ").strip()

if symbol == "+" or symbol == "-" or symbol == "*" or symbol == "/" or symbol == "%":
    print("Valid symbol")
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    if symbol == "%" or "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            if symbol == "+":
                result = num1 + num2
            elif symbol == "-":
                result = num1 - num2
            elif symbol == "*":
                result = num1 * num2
            elif symbol == "/":
                result = num1 / num2
            elif symbol == "%":
                result = num1 % num2
            print("Result:", result)
else:
    print("Invalid symbol")