items = []

for number in range(1, 4):
    name = input(f"Item {number}: ")
    price = float(input(f"Price for {name}: "))
    items.append((name, price))

print(f"{'Item':<20}{'Price':>10}")
print("-" * 30)

total = 0
for name, price in items:
    print(f"{name:<20}{price:>10.2f}")
    total += price

print("-" * 30)
print(f"{'Total':<20}{total:>10.2f}")
