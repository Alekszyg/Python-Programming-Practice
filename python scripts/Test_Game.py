import turtle
from random import *
#score
Score = 0
#screen
W = 500
H = 300
wn = turtle.Screen()
wn.title("Game")
wn.setup((W-20)*2,(H-20)*2)
wn.bgcolor("black")
wn.tracer()

#Player
Player = turtle.Turtle()
Player.speed(0)
Player.color("orange")
Player.shape("square")
Player.penup()
Player.goto(0,0)

#A.I
AI = turtle.Turtle()
AI.speed(0)
AI.color("red")
AI.shape("square")
AI.penup()
AI.goto(W-40,H-30)

#pen
Pen = turtle.Turtle()
Pen.speed(0)
Pen.color("blue")
Pen.shape("square")
Pen.penup()
Pen.hideturtle()
Pen.goto(0,H-60)
Pen.write("Player: {}".format(Score),align="center",font=("small fonts",24,"normal"))


#food
Food = turtle.Turtle()
Food.speed(0)
Food.color("red")
Food.shape("square")
Food.shapesize(stretch_len=0.5,stretch_wid=0.5)
Food.penup()
R1 = randint(-W+30,W-30)
R2= randint(-H+30,H-30)
Food.goto(R1,R2)
#Movement

def Player_up():
    y = Player.ycor()
    y += 10
    Player.sety(y)

def Player_down():
    y = Player.ycor()
    y -= 10
    Player.sety(y)

def Player_right():
    x = Player.xcor()
    x += 10
    Player.setx(x)

def Player_left():
    x = Player.xcor()
    x -= 10
    Player.setx(x)

AI_speed = 5
def AI_up():
    y = AI.ycor()
    y += AI_speed
    AI.sety(y)

def AI_down():
    y = AI.ycor()
    y -= AI_speed
    AI.sety(y)

def AI_right():
    x = AI.xcor()
    x += AI_speed
    AI.setx(x)

def AI_left():
    x = AI.xcor()
    x -= AI_speed
    AI.setx(x)

wn.listen()
wn.onkeypress(Player_up,"w")
wn.onkeypress(Player_down,"s")
wn.onkeypress(Player_right,"d")
wn.onkeypress(Player_left,"a")
#main game loop
while True:
    wn.update()

    if Player.ycor() > Food.ycor()-20 and Player.ycor() < Food.ycor()+20 and Player.xcor() > Food.xcor()-20 and Player.xcor() < Food.xcor()+20:
        R1 = randint(-W+30,W-30)
        R2= randint(-H+30,H-30)
        Food.goto(R1,R2)
        Score += 1
        Pen.clear()
        Pen.write("Player: {}".format(Score),align="center",font=("small fonts",24,"normal"))


    if Player.ycor() > AI.ycor():
        AI_up()

    if Player.ycor() < AI.ycor():
        AI_down()

    if Player.xcor() > AI.xcor():
        AI_right()

    if Player.xcor() < AI.xcor():
        AI_left()
    if Player.ycor() > AI.ycor() - 20 and Player.ycor() < AI.ycor() + 20 and Player.xcor() > AI.xcor() - 20 and Player.xcor() < AI.xcor() + 20:

        Player.goto(0,0)
        AI.goto(W - 40, H - 30)
        R2 = randint(-H + 30, H - 30)
        Food.goto(R1, R2)
        Score = 0
        Pen.clear()
        Pen.write("Player: {}".format(Score), align="center", font=("small fonts", 24, "normal"))