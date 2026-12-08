try:
    with open("notes.txt", "r", encoding="utf-8") as file:
        print(f"Line count: {len(file.readlines())}")
except FileNotFoundError:
    print("No notes file found")
