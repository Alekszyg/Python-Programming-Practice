def Prime_Gen1(n):
    if ((6*n)+1) % 5 == 0:
        return 0
    return (6*n)+1

def Prime_Gen2(n):
    if ((6*n)-1) % 5 == 0:
        return 0
    return (6*n)-1

for x in range(1,1001):
    print(x,Prime_Gen2(x))
    print(x+1,Prime_Gen1(x))
