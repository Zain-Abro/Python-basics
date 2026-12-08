title = input("Report title: ")
body = input("Report body: ")
with open("report.txt", "w", encoding="utf-8") as file:
    file.write(title + "\n" + body)
