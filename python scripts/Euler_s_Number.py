from time import *
def Euler_Num(n):
	return (1+(1/n))**n    

start = time()
    
for x in range(1,1):
    print(Euler_Num(x),x,)

print(Euler_Num(1000000))

stop = time()
print(stop-start)
