sentence=input("name is :")
count=0
consonent=0
for i in sentence:
    if i==" ":
        continue
    if i in "aeiouAEIOU":
        count+=1
    if i in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        consonent+=1
print("Total letters of vowels:", count)
print("Total letters of consonants:", consonent)
