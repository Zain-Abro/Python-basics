try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Invalid integer")
else:
    print(f"You entered {number}")
