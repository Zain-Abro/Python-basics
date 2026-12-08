items = input("Enter items separated by spaces: ").split()

try:
    index = int(input("Enter an index: "))
    print(items[index])
except (ValueError, IndexError):
    print("Invalid index")
