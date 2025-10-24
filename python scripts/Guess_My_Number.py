from random import *

try:
    print("hey,guess my number!")
    ran = randint(1,10)

    while True:
        guess = float(input())
        if guess == ran:
            print("nice,you got my number!")
        else:
            if guess > ran:
                print("Lower!")

            if guess < ran:
                print("Higher!")
except Exception as e:
    print(e)



