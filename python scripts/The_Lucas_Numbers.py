from math import *
def Lucas(n):
    G = (1+sqrt(5))/2
    return round(G**n)

for x in range(2,10):
    print(Lucas(x),x+1)
    
    
