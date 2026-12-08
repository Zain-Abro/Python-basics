email = input("Enter an email: ").strip()

try:
    if "@" not in email or "." not in email:
        raise ValueError("Email must contain '@' and '.'")
    print("Email appears valid")
except ValueError as error:
    print(error)
