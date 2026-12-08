def calculate_price(price, discount=10):
    return price - (price * discount / 100)


print(calculate_price(1000))
