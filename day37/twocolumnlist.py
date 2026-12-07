items = input("Enter items separated by commas: ").split(",")
items = [item.strip() for item in items]

for index in range(0, len(items), 2):
    left_item = items[index]
    right_item = items[index + 1] if index + 1 < len(items) else ""
    print(f"{left_item:<20}{right_item:<20}")