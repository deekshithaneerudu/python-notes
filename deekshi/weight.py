weight = int(input("enter a number"))
if weight<50:
    print("under weight")
elif weight in range (50,80):
    print("normal")
elif weight>80:
    print("over weight")