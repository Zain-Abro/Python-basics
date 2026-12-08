numbers = [int(value) for value in input("Enter numbers: ").split()]
print([number for number in numbers if number % 2 == 0])
