path = input("Enter a text file path: ")

try:
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
except FileNotFoundError:
    print("File not found")
else:
    words = sum(len(line.split()) for line in lines)
    print(f"Lines: {len(lines)}")
    print(f"Words: {words}")
