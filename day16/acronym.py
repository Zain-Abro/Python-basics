##ask for a phrase print its acronym in capitals
##example portable netword graphics
##PNG
phrase=input("any phrase:")
phrase1=phrase.upper().split()
acronym=""
for word in phrase1:
    acronym=acronym+word[0]
print(acronym)
