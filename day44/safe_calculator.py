try:
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    operation = input("Operation (+, -, *, /): ").strip()

    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    elif operation == "/":
        result = first / second
    else:
        raise ValueError("Unknown operation")
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError as error:
    print(f"Invalid input: {error}")
else:
    print(f"Result: {result}")
