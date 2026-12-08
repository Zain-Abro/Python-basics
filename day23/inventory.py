inventory = {
    "pen": 10,
    "notebook": 5,
    "eraser": 20,
}

item = input("Item to check: ").strip().lower()
quantity = inventory.get(item)

if quantity is None:
    print("Item not found")
elif quantity == 0:
    print("Out of stock")
else:
    print(f"{item.title()} available: {quantity}")
