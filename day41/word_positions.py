text = input("Enter a sentence: ").lower()
positions = {}

for index, word in enumerate(text.split(), start=1):
    positions.setdefault(word, []).append(index)

for word, indexes in positions.items():
    print(f"{word}: {indexes}")
