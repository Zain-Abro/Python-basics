while True:
    num=int(input("enter the the choice (1 km,2 kg,3exit):"))
    if num==1:
        km=int(input("enter distance (KM):"))
        mile=km*0.621
        print(f"distance { mile} mile")
    elif num==2:
        kg=int(input("enter weight (KG):"))
        pound=kg*2.205
        print(f" weight :{pound} pounds")
    elif num==3:
        print("exit")
        break
    else:
        print("invalid number")
