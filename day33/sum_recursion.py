def sum_to(number):
    if number == 0:
        return 0
    return number + sum_to(number - 1)


print(sum_to(10))
