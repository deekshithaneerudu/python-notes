balance = float(input("Enter your account balance"))
withdraw = float(input("Enter withdrawal amount: "))

if withdraw>balance:
    print("Insufficient balance")
elif withdraw % 100!=0:
    print("Please enter the amount in multiples of 100")
else:
    balance-=withdraw
    print("Withdrawal successful!")
    print("remaining balance:",balance)