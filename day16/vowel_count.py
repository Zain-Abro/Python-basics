text = input("Enter text: ").lower()
count = sum(text.count(vowel) for vowel in "aeiou")
print(f"Vowel count: {count}")
