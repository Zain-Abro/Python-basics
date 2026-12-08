left = input("Enter first list: ").split()
right = input("Enter second list: ").split()

common = sorted(set(left) & set(right))
print("Common elements:", common)
