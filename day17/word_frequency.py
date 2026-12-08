##ASK FOR SENTENCE FOR EACH DIFFERENT WORD PRINT HOW
##MANY TIMES IT APPEARS IGNORE CASE
sentence = input("Sentence: ")
frequencies = {}

for word in sentence.lower().split():
    frequencies[word] = frequencies.get(word, 0) + 1

for word, count in frequencies.items():
    print(f"{word}: {count}")
