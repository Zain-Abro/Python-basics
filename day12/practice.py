print("**************************Task 01 *******************")
for i in range(1,7):
    if i==7:
        break
    print(i,end=" ")
print()
print("*********Task 02*****************")
for i in range(1,20):
    if i % 3==0:
        continue
    print(i,end=" ")

print("********************Task 03************************")
num = int(input("Enter the number :"))
prime=True
for i in range(2,num):
    if num%i==0:
        prime=False
        break
    
if prime==True:
    print("Prime")
else:
    print("Not Prime")