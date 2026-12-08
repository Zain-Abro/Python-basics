text = input("Text: ").lower()
frequencies = {}

for character in text:
    if character.isalpha():
        frequencies[character] = frequencies.get(character, 0) + 1

for character, count in frequencies.items():
    print(f"{character}: {count}")
