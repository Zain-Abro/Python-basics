first = set(input("First set: ").split())
second = set(input("Second set: ").split())
print("Subset:", first.issubset(second))
print("Disjoint:", first.isdisjoint(second))
