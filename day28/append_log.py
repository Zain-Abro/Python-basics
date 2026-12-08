message = input("Log message: ")
with open("activity.log", "a", encoding="utf-8") as file:
    file.write(message + "\n")
