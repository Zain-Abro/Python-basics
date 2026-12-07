raw = "  ALI khan   "
clean=raw.strip().title()
print(clean)
n= "  1,500 ".strip().replace(",","")
print(int(n)+ 100)



sent=input("sent:")
a=sent.replace("  ","!").strip().upper()
print(a)

sent=input("sent:")
a=sent.strip().upper()
print(a,"!")

blog=input("blog:")
a=blog.lower().replace(" ","-")
print(a)
names=input("names:")
name=names.split()

