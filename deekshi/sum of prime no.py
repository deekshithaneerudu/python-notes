num = 100
total = 0

while num <= 500:
    factors = 0
    i = 1
    while i<= num:
        if num % i == 0:
            factors += 1
        i +=1 
    if factors == 2:
        total += num
    num += 1
print("sum =", total)    