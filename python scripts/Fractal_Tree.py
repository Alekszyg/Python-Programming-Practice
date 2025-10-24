from time import *
from turtle import *
T = Turtle()
T.left(90)
T.speed(0)
A = 30
start = time()
def draw(l):
    if(l<0.5):
        return
    else:
        T.forward(l*1.5)
        T.left(A)
        draw(l/2)
        T.right(A*2)
        draw(l/2)
        T.left(A)
        T.backward(l*1.5)

draw(100)
stop = time()
print(stop-start)
