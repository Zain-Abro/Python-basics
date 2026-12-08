library = {}

for number in range(1, 4):
    title = input(f"Book {number} title: ").strip()
    library[title] = input("Author: ").strip()

print("Library:")
for title, author in library.items():
    print(f"{title} - {author}")
