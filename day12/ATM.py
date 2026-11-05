print("\t\t WEL COME TO HBL BANK DADU BRANCH\t\t")
pin =int(input("Enter Your PIN :"))
count =0
while pin!=4321:
    count+=1
    if count==3:
        print("Total Attempts :",count)
        print("Card Blocked due to 3 attempts")
        break
    else:
        pin=int(input("Enter Your PIN :"))
if pin==4321:
    print("Successfully Logged in ")
print("1.Withdraw")
print("2.Deposit")
print("Check balance ")

balance =15000

choice =int(input("Enter Your Choice :"))
if choice==1:
    withdraw=int(input("Enter Your amount :"))
    if withdraw<=balance:
        balance=balance-withdraw
        print("Remaining Amount :",balance)
    else:
        print("Invalid Amount")
elif choice==2:
    deposit=int(input("Enter Your amount :"))
    balance=balance+deposit
    print("Deposit Amount :",deposit)
    print("After Deposit Your Balance  :",balance)


