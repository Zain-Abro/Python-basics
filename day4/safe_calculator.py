first_text = input("Enter first number: ").strip()
second_text = input("Enter second number: ").strip()
operation = input("Operation (+, -, *, /): ").strip()

if first_text.replace(".", "", 1).isdigit() and second_text.replace(".", "", 1).isdigit():
    first = float(first_text)
    second = float(second_text)

    if operation == "+":
        print(f"Result: {first + second}")
    elif operation == "-":
        print(f"Result: {first - second}")
    elif operation == "*":
        print(f"Result: {first * second}")
    elif operation == "/":
        if second == 0:
            print("Cannot divide by zero")
        else:
            print(f"Result: {first / second}")
    else:
        print("Invalid operation")
else:
    print("Invalid input")
