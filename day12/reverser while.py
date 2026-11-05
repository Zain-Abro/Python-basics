# num=int(input("number :"))
# reverse=0
# while num>0:
#     last=num%10
#     reverse=reverse*10+last
#     num=num//10
# print(reverse)

# age =int(input("Enter the Age :"))
# while age < 0 or age >120:
#     print("Invalid Age ,try again")
#     age=int(input("Enter the age :"))
# print("Saved :",age)

print("****************Task 01*****************")
marks =int(input("Enter the marks :"))
while marks < 0 or marks >100:
    print("Invalid Marks ")
    marks=int(input("Enter the marks :"))
print("Marks Saved :",marks)

print("***********************Task 02*****************")
number =int(input("Enter a Number :"))
while number <=0 or number >=0:
    if number%2==0:
        print("Thank You")
        break
    else:
        number=int(input("Enter a number"))
print("Even Number :",number)

print("***************************Task 03*********************")
pin=int(input("Enter Your PIN :"))

count =0
while pin !=1234:
    count+=1
    if count==3:
        print("No. of Attempts :",count)
        print("3 wrong Tries : Card Blocked")
        break
    else:
        pin=int(input("Enter Your PIN :"))

if pin == 1234:
        print("No. of attempts :",count)
        print("Correct : Welcome")
