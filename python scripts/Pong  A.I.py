import turtle
#W:700 H:350 FS
#screen
W = 700
H = 350
wn = turtle.Screen()
wn.title("Pong")
wn.setup(width=W*2,height=H*2)
wn.bgcolor("black")
wn.tracer()


#score
Score_1 = 0
Score_2 = 0

#Player 1
Player_1 = turtle.Turtle()
Player_1.speed(0)
Player_1.color("white")
Player_1.shape("square")
Player_1.shapesize(stretch_len=1,stretch_wid=5)
Player_1.penup()
Player_1.goto(-W+50,0)

#A.I
AI = turtle.Turtle()
AI.speed(0)
AI.color("white")
AI.shape("square")
AI.shapesize(stretch_len=1,stretch_wid=5)
AI.penup()
AI.goto(W-50,0)

#Ball
Ball = turtle.Turtle()
Ball.speed(0)
Ball.color("white")
Ball.shape("square")
Ball.penup()
Ball.goto(0,0)
Ball.dx = 8
Ball.dy = 8

#Pen
Pen = turtle.Turtle()
Pen.speed(0)
Pen.color("white")
Pen.penup()
Pen.hideturtle()
Pen.goto(0,H-40)
Pen.write("Player: {}                     A.I: {}".format(Score_1,Score_2),align="center",font=("small fonts",24,"normal"))

#movement
#Player 1
def Player_1_up():
    y = Player_1.ycor()
    y += 20
    Player_1.sety(y)

def Player_1_down():
    y = Player_1.ycor()
    y += -20
    Player_1.sety(y)
    
#A.I
def AI_up():
    y = AI.ycor()
    y += 20
    AI.sety(y)

def AI_down():
    y = AI.ycor()
    y += -20
    AI.sety(y)

wn.listen()
wn.onkeypress(Player_1_up,"w")
wn.onkeypress(Player_1_down,"s")

#main game loop
while True:
    wn.update()
        
#Ball Movement
    Ball.setx(Ball.dx + Ball.xcor())
    Ball.sety(Ball.dy + Ball.ycor())
#Border checking
    if Ball.ycor()>H-10:
        Ball.sety(H-10)
        Ball.dy *= -1
        
    if Ball.ycor()<-H+10:
        Ball.sety(-H+10)
        Ball.dy *= -1
        
    if Ball.xcor()>W-30:
        Ball.goto(0,0)
        Ball.dx *= -1
        Score_1 += 1
        Pen.clear()
        Pen.write("Player: {}                     A.I: {}".format(Score_1,Score_2),align="center",font=("small fonts",24,"normal"))

    if Ball.xcor()<-W+30:
        Ball.goto(0,0)
        Ball.dx *= -1
        Score_2 += 1
        Pen.clear()
        Pen.write("Player: {}                     A.I: {}".format(Score_1,Score_2),align="center",font=("small fonts",24,"normal"))

#Ball and Player collisions
    if Ball.xcor() > W-60 and Ball.xcor() < W-50 and Ball.ycor() < AI.ycor() + 50 and Ball.ycor() > AI.ycor() - 50:
        Ball.setx(W-60)
        Ball.dx *= -1

    if Ball.xcor() < -W+60 and Ball.xcor() < -W+50 and Ball.ycor() < Player_1.ycor() + 50 and Ball.ycor() > Player_1.ycor() - 50:
        Ball.setx(-W+60)
        Ball.dx *= -1

#A.I
    if Ball.ycor() > AI.ycor() + 45.7:
        AI_up()

    if Ball.ycor() < AI.ycor() - 45.7:
         AI_down()      
