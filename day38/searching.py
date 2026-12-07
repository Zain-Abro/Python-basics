sent=input("sent:")
letter=input("letter:")
print(sent.count(letter))



email=input("email:")
n=email.find("@")
print(email[n+1:])
print(email[:n])


sent=input("sent:")
word=input("word:")
n1=sent.find(word)
print("position of word:",n1)
print("position of  word second time:",sent.find(word,n1+1))

