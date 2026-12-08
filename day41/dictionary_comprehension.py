numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
squares = {number: number ** 2 for number in numbers}

for number, square in squares.items():
    print(f"{number} squared is {square}")
