phonebook = {}

while True:
    print("\n1. Add  2. Search  3. Show all  4. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        phonebook[name] = input("Phone number: ").strip()
    elif choice == "2":
        name = input("Name: ").strip()
        print(phonebook.get(name, "Contact not found"))
    elif choice == "3":
        for name, number in phonebook.items():
            print(f"{name}: {number}")
    elif choice == "4":
        break
