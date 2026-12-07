##ask for a mobile number remove  spaces and dashes
##valid if : 11 digits,onlydigits,startswith03
##print valid or invalid

mobile_number = input("num:")

mobile_number = mobile_number.replace(" ", "").replace("-", "")

if len(mobile_number) == 11 and mobile_number.isdigit() and mobile_number.startswith("03"):
    print("valid")
else:
    print("invalid")

