items = input("Enter items separated by spaces: ").split()
index_text = input("Enter an index: ").strip()

if index_text.lstrip("-").isdigit():
    index = int(index_text)
    if -len(items) <= index < len(items):
        print(items[index])
    else:
        print("Invalid index")
else:
    print("Invalid index")
