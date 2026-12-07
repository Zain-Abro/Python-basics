text = input("Text: ")
unique_characters = ""

for character in text:
    if character not in unique_characters:
        unique_characters += character

print("Without repeated characters:", unique_characters)
