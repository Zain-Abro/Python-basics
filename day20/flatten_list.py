nested = [[1, 2], [3, 4], [5]]
flat = [item for row in nested for item in row]
print(flat)
