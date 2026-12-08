items = input("Enter items separated by spaces: ").split()
unique_items = list(dict.fromkeys(items))

print("Original:", items)
print("Unique:", unique_items)
