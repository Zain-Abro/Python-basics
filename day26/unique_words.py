text = input("Enter a sentence: ")
words = sorted(set(word.lower().strip(".,!?") for word in text.split()))

print("Unique words:", words)
print("Count:", len(words))
