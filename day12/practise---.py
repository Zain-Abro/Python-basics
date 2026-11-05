numb=int(input("enter no:"))

while numb< 0 or numb>=0:
    if numb==0:
        print("neither even nor odd")
        break
    if numb%2==0:
        print("thankyou")
        break
    else:
        numb=int(input("enter no:"))