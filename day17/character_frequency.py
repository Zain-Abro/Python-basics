text = input("Enter text: ").lower()
for character in sorted(set(text)):
    if character != " ":
        print(character, text.count(character))
