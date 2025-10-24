
def inf(n):
    n -= (n*2)
    return (2 ** n-1)-((2 ** n-1) * 2)

print(inf(0))

for x in range(1,55):
    print(inf(x))
