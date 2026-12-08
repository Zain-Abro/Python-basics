def student_details(name, **details):
    print(name)
    for key, value in details.items():
        print(f"{key}: {value}")


student_details("Zain", age=20, course="Python")
