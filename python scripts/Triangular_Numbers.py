from time import *
def tri(n):
    return ((n*(n+1))/2)

start = time()

for x in range(1,1000):
    print(tri(x),x)

print(tri(1))

stop = time()
print("Time",stop-start)
