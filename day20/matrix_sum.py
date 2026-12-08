rows = []
for row_number in range(2):
    row = [int(value) for value in input(f"Row {row_number + 1}: ").split()]
    rows.append(row)

print(sum(sum(row) for row in rows))
