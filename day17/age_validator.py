age_text = input("Enter your age: ").strip()

if age_text.isdigit():
    age = int(age_text)
    if 0 <= age <= 120:
        print("Age accepted")
    else:
        print("Invalid age: Age must be between 0 and 120")
else:
    print("Invalid age: Please enter digits only")
