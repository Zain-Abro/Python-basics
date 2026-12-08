entry = input("Write your journal entry: ")

with open("journal.txt", "a", encoding="utf-8") as file:
    file.write(entry + "\n")

print("Entry saved.")
