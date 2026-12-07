text=input("text:")


rev = text[::-1]
words = rev.split()
words=words[::-1]
encoded = " ".join(words)
print("Encoded:", encoded)

rev2 = encoded[::-1]
words2 = rev2.split()
words2=words2[::-1]
decoded = " ".join(words2)
print("Decoded:", decoded)
