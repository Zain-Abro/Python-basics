allowed = {"admin", "manager", "teacher"}
role = input("Enter your role: ").strip().lower()

if role in allowed:
    print("Access granted")
else:
    print("Access denied")
