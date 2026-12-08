##ask for password 8 characters not all letters
##and not all digits
##prints strong or weak
pas=input("pas:")
if len(pas)>= 8 and not pas.isalpha() and not pas.isdigit():
    print("strong")
else:
    print("weak")

