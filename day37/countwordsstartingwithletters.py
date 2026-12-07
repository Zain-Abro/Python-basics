sent=input("sentence:")
letter=input("letter:")

words=sent.lower().split()
count=0

for word in words:
    if word.startswith(letter.lower()):
        count=count+1
print("words which starts with letter:",count)