email = input("Enter an email: ").strip()

if email.count("@") == 1 and email.endswith((".com", ".org", ".net")):
    print("Email appears valid")
else:
    print("Invalid email")
