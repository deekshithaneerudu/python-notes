temperature = int(input("Enter temperature in celsius"))

if temperature<20:
    print("Cold")
if temperature in range (20,35):
    print("Warm")
if temperature>35:
    print("Hot")