import sys
sys.setrecursionlimit(3500)
def Pi(n):
    if n == 1:
         return 1-(1/3)
    if n%2 == 0:
        return (Pi(n-1)+(1/((n*2)+1)))
    return (Pi(n-1)-(1/((n*2)+1)))

for x in range(1,3300):
    print(Pi(x)*4)
