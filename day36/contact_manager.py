contacts = {}

while True:
    print("1. Add  2. Search  3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ").strip()
        contacts[name] = input("Phone: ").strip()
    elif choice == "2":
        name = input("Name: ").strip()
        print(contacts.get(name, "Contact not found"))
    elif choice == "3":
        break
