marks=float(input("Enter your marks (0-100): "))
if marks<35:
    print("Fail")
elif marks in range (35,59):
    print("Pass")
elif marks in range (60,84):
    print("First Class")
if marks >84:
    print("Distinction")