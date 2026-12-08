try:
    with open("journal.txt", "r", encoding="utf-8") as file:
        entries = file.readlines()
except FileNotFoundError:
    print("No journal entries found.")
else:
    print("Journal entries:")
    for number, entry in enumerate(entries, start=1):
        print(f"{number}. {entry.strip()}")
