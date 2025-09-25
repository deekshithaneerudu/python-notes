n1 = int(input("enter first number"))
n2 = int(input("enter first number"))
def mul_numbers(a,b):
    return a*b
result = mul_numbers(n1,n2)
print(result)

n = int(input("enter number"))
def is_even(num):
    if num % 2 == 0:
        print("even")
    else:
        print("odd")
is_even(n)

n1 = int(input("enter number"))
def factorial (n):
    result = 1
    for  i in range (1,n+1):
        result *=1
    return result
print(factorial(n1))

def factorial(n):
    fact = 1
    for i in range (1,n+1):
        fact *=i
    return fact
num = int(input("enter a number:"))
print("factorial of",num,"is",factorial(num))

def largest_of_three(a,b,c):
    return max(a,b,c)
a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third number:"))
print("largest is:", largest_of_three(a,b,c))

str=input("enter string")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))

def count_vowels(s):
    vowels="aeiouAEIOU"
    count=0
    for ch in s:
        if ch in vowels:
            count +=1
    return count
    
s = input("enter a string:")
print("number of vowels:",count_vowels(s))



a=int(input('enter first number'))
b=int(input('enter second number'))
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

a=int(input('enter a number'))
b=int(input('enter a number'))
# print(X,Y)
# X,Y=Y,X
# print(X,Y)
print("after swapping: a=",a," b =",b)

a=int(input('enter a number'))
b=int(input('enter a number'))
if a==b:
    print("both are equal")
else:
    print("both are not equal")

def is_sorted(arr):
    n = len(arr)
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

n = int(input())
arr = list(map(int, input().split()))

print(str(is_sorted(arr)).lower())


