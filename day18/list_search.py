items = input("Enter items: ").split()
item = input("Search: ")
print("Found" if item in items else "Not found")
