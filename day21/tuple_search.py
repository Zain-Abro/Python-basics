items = tuple(input("Enter items: ").split())
item = input("Search: ")
print(items.index(item) if item in items else "Not found")
