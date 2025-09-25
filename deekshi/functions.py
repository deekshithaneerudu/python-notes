def greet():
    print("welcome to python functions!")
greet()

def greet_user(name):
    print("hello,",name)
greet_user("hero")

def add(a,b):
    print("sum is:",a+b)
add(5,10)

def introduce(name,age):
    print(f"My name is {name} and I am {age} years old")
introduce(age = 29,name = "hero")

def greet(name = "Guest"):
    print("hello,",name)
greet()
greet("ram")