def PythonOS():
    import random
    import os
    import math
    import time
    try:
        print("\nWelcome to PythonOS!")

        while True:
            main = input()
            #time
            if main =="Ctime":
                print(time.asctime())

            if main =="Stime":
                start = time.time()
                print("Started")

            if main =="timeS":
                stop = time.time()
                print(stop-start)

            if main =="Restart":
                PythonOS()

            if main =="help":
                print("""
brackets mean consecutive commands
Reset:resets OS
Ctime:gives you current time and date
Stime:starts counter
timeS:shows the newest counter 
save:to save or create file
read:to read a file
append:to append a file
del:to delete a file
operation and then the numbers
two of the operation makes you add 3 numbers                                      
GMN:guess my number
""")         
            #files
            if main =="save":
                print("Name:")
                name = input()
                if name == "Restart":
                    PythonOS()
                print("Text:")
                text = input()
                savefile = open(name,"w")
                savefile.write(text)
                savefile.close
                print("Saved")

            if main =="read":
                print("Name:")
                name = input()
                if name == "Restart":
                    PythonOS()
                savefile = open(name,"r").read()
                savefile = open(name,"r").read()
                print(savefile)
                
            if main =="append":
                print("Name:")
                name = input()
                if name == "Restart":
                    PythonOS()
                print("Text:")
                text = input()
                savefile = open(name,"a")
                savefile.write(text)
                savefile.close()
                print("Appended")

            if main =="del":
                print("Name:")
                name = input()
                os.remove(name)
                print("Deleted")

            #Math
            if main == "+":
                num1 = float(input())
                num2 = float(input())
                print(num1+num2)

            if main == "-":
                num1 = float(input())
                num2 = float(input())
                print(num1-num2)

            if main == "*":
                num1 = float(input())
                num2 = float(input())
                print(num1*num2)

            if main == "^":
                num1 = float(input())
                num2 = float(input())
                print(num1**num2)

            if main == "/":
                num1 = float(input())
                num2 = float(input())
                print(num1/num2)

            if main == "%":
                num1 = float(input())
                num2 = float(input())
                print(num1%num2)

            if main =="sqrt":
                num1 = float(input())
                print(math.sqrt(num1))
            if main == "++":
                num1 = float(input())
                num2 = float(input())
                num3 = float(input())
                print(num1+num2+num3)

            if main == "--":
                num1 = float(input())
                num2 = float(input())
                num3 = float(input())
                print(num1-num2-num3)

            if main == "**":
                num1 = float(input())
                num2 = float(input())
                num3 = float(input())
                print(num1*num2*num3)

            if main == "***":
                num1 = float(input())
                num2 = int(input())
                for n in range(1,num2+1):
                    x = num1 * n   
                    print(x,n)

            if main == "^^":
                num1 = float(input())
                num2 = int(input())
                for x in range(1,num2+1):
                    print(num1**x,x)

            if main == "//":
                num1 = float(input())
                num2 = float(input())
                num3 = float(input())
                print(num1/num2/num3)
            #Guess My Number
            if main == "GMN":
                r = float(input("hey,guess my number!,one between "))
                ran = random.randint(1,r)

                while True:
                    guess = float(input())
                    if guess == ran:
                        print("nice,you got my number!")
                        PythonOS()
                    else:
                        if guess > ran:
                            print("Lower!")

                        if guess < ran:
                            print("Higher!")

    except Exception as e:
        print("Error!")
        PythonOS()
PythonOS()
