source = input("Source file: ")
destination = input("Destination file: ")

try:
    with open(source, "r", encoding="utf-8") as source_file:
        content = source_file.read()
    with open(destination, "w", encoding="utf-8") as destination_file:
        destination_file.write(content)
except FileNotFoundError:
    print("Source file not found")
else:
    print("File copied successfully")
