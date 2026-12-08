item = input("Add item to shopping list: ").strip()

with open("shopping.txt", "a", encoding="utf-8") as file:
    file.write(item + "\n")

with open("shopping.txt", "r", encoding="utf-8") as file:
    print("Shopping list:")
    print(file.read())
