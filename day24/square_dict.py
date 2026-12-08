numbers = [int(value) for value in input("Enter numbers: ").split()]
squares = {number: number ** 2 for number in numbers}
print(squares)
