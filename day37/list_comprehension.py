numbers = [number for number in range(1, 11)]
even_numbers = [number for number in numbers if number % 2 == 0]
squares = [number ** 2 for number in numbers]

print("Numbers:", numbers)
print("Even:", even_numbers)
print("Squares:", squares)
