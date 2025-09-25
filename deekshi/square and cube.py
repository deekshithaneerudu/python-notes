def multiply(x,y):
    result = 0 
    for i in range(y):
        result += x
    return result
num = int(input("Enter a number: "))

square = multiply(num,num) #num*num
cube= multiply(square,num) #num*num*num

print("square of", num, "=", square)
print("cube of", num, "=", cube)