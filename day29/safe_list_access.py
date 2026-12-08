items = input("Enter items: ").split()
try:
    index = int(input("Index: "))
    print(items[index])
except (ValueError, IndexError):
    print("Invalid index")
