num = 100

while num <= 500:
    i = 2
    is_prime = True

    while i * i <= num:
        if num % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime and num > 1:
        print(num)
    num +=1


    