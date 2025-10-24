import time
from random import *
import turtle
W = 300
H = 300
wn = turtle.Screen()
wn.bgcolor("green")
wn.setup(W*2,H*2)
wn.title("snake")
wn.tracer()

segments = []

head = turtle.Turtle()
head.speed(0)
head.color("black")
head.shape("square")
head.penup()
head.goto(0,0)
head.direction = "stop"

Food = turtle.Turtle()
Food.shape("circle")
Food.color("red")
Food.penup()
Food.speed(0)
ran1 = randint(-W+20,W-20)
ran2 = randint(-H+20,H-20)
Food.goto(ran1,ran2)

def Go_up():
    head.direction = "up"

def Go_down():
    head.direction = "down"
    
def Go_right():
    head.direction = "right"

def Go_left():
    head.direction = "left"

def Move():
    if head.direction == "up":
        y = head.ycor()
        y += 20
        head.sety(y)
                    
    if head.direction == "down":
        y = head.ycor()
        y -= 20
        head.sety(y)

    if head.direction == "right":
        x = head.xcor()
        x += 20
        head.setx(x)

    if head.direction == "left":
        x = head.xcor()
        x -= 20
        head.setx(x)

wn.listen()
wn.onkeypress(Go_up,"w")
wn.onkeypress(Go_down,"s")
wn.onkeypress(Go_right,"d")
wn.onkeypress(Go_left,"a")
while True:
    wn.update()
    Move()
    time.sleep(0.1)
    if head.distance(Food) < 20:
        ran1 = randint(-W + 20, W - 20)
        ran2 = randint(-H + 20, H - 20)
        Food.goto(ran1, ran2)
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.penup()
        new_segment.color("blue")
        segments.append(new_segment)

    for n in range(len(segments)-1,0,-1):
        x = segments[n - 1].xcor()
        y = segments[n - 1].ycor()
        segments[n].goto(x,y)

    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)