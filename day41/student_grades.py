students = {}

for number in range(1, 4):
    name = input(f"Student {number} name: ").strip()
    grade = int(input(f"Grade for {name}: "))
    students[name] = grade

print("Student grades:")
for name, grade in students.items():
    print(f"{name}: {grade}")

print(f"Average: {sum(students.values()) / len(students):.2f}")
