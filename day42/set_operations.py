first = set(input("Enter first group: ").split())
second = set(input("Enter second group: ").split())

print("Union:", sorted(first | second))
print("Intersection:", sorted(first & second))
print("Only in first:", sorted(first - second))
