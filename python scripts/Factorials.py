def fact(n):
    if n==1:
        return 1
    return n * fact(n-1)

    
     
for x in range(1,101):
    print(fact(x))
