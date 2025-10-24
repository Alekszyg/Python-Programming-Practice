def prime(n):
    for x in range(2,n):
        if n % x == 0:
            return
    return n

for x in range(1,1001):
    print(prime(x))

