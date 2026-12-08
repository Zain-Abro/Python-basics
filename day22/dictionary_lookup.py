products = {"pen": 20, "book": 500, "bag": 1500}
item = input("Item: ").lower()
print(products.get(item, "Not available"))
