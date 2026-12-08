class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def is_passed(self):
        return self.grade >= 50


student = Student("Ali", 75)
print("Passed" if student.is_passed() else "Failed")
