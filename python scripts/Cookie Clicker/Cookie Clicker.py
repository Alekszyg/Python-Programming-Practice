import pygame
import math
import time
import pickle
import time
pygame.init()

#Save States
if 1 == 1:
    Data = [10000,0,0,0,0,0,0]
    pickle.dump(Data,open("Data","wb"))
    
#Game Data
Data = pickle.load(open("Data","rb"))

Normal_Font = pygame.font.SysFont("Arial",30,False)

Clickers = Data[1]
Clicker_Price = 10
Clicker_CPS = 0.1
New_Clicker_Price = Clicker_Price * ((1+(1/5)) ** Clickers)
Total_Clickers_CPS = Clicker_CPS * Clickers

Grandmas = Data[2]
Grandma_Price = 110
Grandma_CPS = 1
New_Grandma_Price = Grandma_Price * ((1+(1/5)) ** Grandmas)
Total_Grandmas_CPS = Grandma_CPS * Grandmas

Farms = Data[3]
Farm_Price = 1400
Farm_CPS = 12
New_Farm_Price = Farm_Price * ((1+(1/5)) ** Farms)
Total_Farms_CPS = Farm_CPS * Farms

Mines = Data[4]
Mine_Price = 12000
Mine_CPS = 52
New_Mine_Price = Mine_Price * ((1+(1/5)) ** Mines)
Total_Mines_CPS = Mine_CPS * Mines

Factories = Data[5]
Factory_Price = 135000
Factory_CPS = 280
New_Factory_Price = Factory_Price * ((1+(1/5)) ** Factories)
Total_Factories_CPS = Factory_CPS * Factories

Power_True = Data[6]
Power_Click_Price = 250
New_Power_Click_Price = (Power_Click_Price * 4**Power_True)

Cookies = Data[0]
def Change_CPS():
    global CPS
    CPS = (Total_Clickers_CPS * 2**Power_True) + Total_Grandmas_CPS +\
                      Total_Farms_CPS + Total_Mines_CPS+Total_Factories_CPS
Change_CPS()
def Data():
    Data = (Cookies,Clickers,Grandmas,Farms,Mines,Factories,Power_True)

def wipe():
    global Cookies
    global Clickers
    global Grandmas
    global Farms
    global Mines
    global Factories
    global Power_True
    
    global Clicker_CPS
    global Grandma_CPS
    global Farm_CPS
    global Mine_CPS
    global Factory_CPS
    
    global Total_Clickers_CPS
    global Total_Grandmas_CPS
    global Total_Farms_CPS
    global Total_Mines_CPS
    global Total_Factories_CPS
    global CPS
    
    global New_Clicker_Price
    global New_Grandma_Price
    global New_Farm_Price
    global New_Mine_Price
    global New_Factories_Price
    global New_Power_Click_Price
    Cookies = 0
    Clickers = 0
    Grandmas = 0
    Farms = 0
    Mines = 0
    Factories = 0
    Power_True = 1
    Data()
    pickle.dump(Data,open("Data","wb"))
    
    Total_Clickers_CPS = Clickers * Clicker_CPS
    New_Clicker_Price = Clicker_Price * ((1+(1/5)) ** Clickers)

    Total_Grandmas_CPS = Grandmas * Grandma_CPS
    New_Grandma_Price = Grandma_Price * ((1+(1/5)) ** Grandmas)

    Total_Farms_CPS = Farms * Farm_CPS
    New_Farm_Price = Farm_Price * ((1+(1/5)) ** Farms)
    
    Total_Mines_CPS = Mines * Mine_CPS
    New_Mines_Price = Mine_Price * ((1+(1/5)) ** Mines)

    Total_Factories_CPS = Factory_CPS * Factories
    New_Factory_Price = Factory_Price * ((1+(1/5)) ** Factories)

    New_Power_Click_Price = (Power_Click_Price * 4**Power_True)

    CPS = 0
#Display
Display_x = 1300
Display_y = 690
gamedisplay = pygame.display.set_mode((Display_x,Display_y))
pygame.display.set_caption("Cookie Clicker")

#Score
def Cookie_Text():
    Font = pygame.font.SysFont("Arial",30,True)
    text = Font.render("Cookies: "+ str(int(Cookies//1)),1,(0,0,0))
    gamedisplay.blit(text,(0,0))
        
        
def CPS_Text():
    Font = pygame.font.SysFont("Arial",30,True)
    text = Font.render("CPS: "+ str("{0:.1f}".format(CPS)),1,(0,0,0))
    gamedisplay.blit(text,(0,30))

#Store Text
def Store_Text():
    Font = pygame.font.SysFont("Arial",80,True)
    text = Font.render("Store",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-250,20))

#Clicker Store
def Clicker_Store():
    if Display_x > Mouse[0] > Display_x-300 and 201 > Mouse[1] > 101:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-300,101,300,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-300,101,300,100))
        
    text = Normal_Font.render("Clicker",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-300,100))

    Font = pygame.font.SysFont("Arial",60,True)
    text = Font.render(""+ str(int(Clickers)),1,white)
    gamedisplay.blit(text,(Display_x-65,115))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("CPS: "+ str(Clicker_CPS*2**Power_True),1,black)
    gamedisplay.blit(text,(Display_x-300,128))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Clicker_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-300,145))

#Grandma Store
def Grandma_Store():
    if Display_x > Mouse[0] > Display_x-300 and 302 > Mouse[1] > 202:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-300,202,300,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-300,202,300,100))
        
    text = Normal_Font.render("Grandma",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-300,201))

    Font = pygame.font.SysFont("Arial",60,True)
    text = Font.render(""+ str(int(Grandmas)),1,white)
    gamedisplay.blit(text,(Display_x-65,216))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("CPS: "+ str(Grandma_CPS),1,black)
    gamedisplay.blit(text,(Display_x-300,229))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Grandma_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-300,246))

#Farm Store
def Farm_Store():
    if Display_x > Mouse[0] > Display_x-300 and 403 > Mouse[1] > 303:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-300,303,300,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-300,303,300,100))
        
    text = Normal_Font.render("Farm",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-300,302))

    Font = pygame.font.SysFont("Arial",60,True)
    text = Font.render(""+ str(int(Farms)),1,white)
    gamedisplay.blit(text,(Display_x-65,317))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("CPS: "+ str(Farm_CPS),1,black)
    gamedisplay.blit(text,(Display_x-300,330))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Farm_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-300,347))

#Mine Store    
def Mine_Store():
    if Display_x > Mouse[0] > Display_x-300 and 504 > Mouse[1] > 404:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-300,404,300,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-300,404,300,100))
        
    text = Normal_Font.render("Mine",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-300,403))

    Font = pygame.font.SysFont("Arial",60,True)
    text = Font.render(""+ str(int(Mines)),1,white)
    gamedisplay.blit(text,(Display_x-65,418))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("CPS: "+ str(Mine_CPS),1,black)
    gamedisplay.blit(text,(Display_x-300,431))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Mine_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-300,448))
#Factory Store
def Factory_Store():
    if Display_x > Mouse[0] > Display_x-300 and 605 > Mouse[1] > 505:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-300,505,300,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-300,505,300,100))
        
    text = Normal_Font.render("Factory",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-300,504))

    Font = pygame.font.SysFont("Arial",60,True)
    text = Font.render(""+ str(int(Factories)),1,white)
    gamedisplay.blit(text,(Display_x-65,519))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("CPS: "+ str(Factory_CPS),1,black)
    gamedisplay.blit(text,(Display_x-300,532))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Factory_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-300,549))
    
def Power_Click_Store():
    if Display_x-300 > Mouse[0] > Display_x-402 and 100 > Mouse[1] > 0:
        pygame.draw.rect(gamedisplay,(255, 123, 30),(Display_x-401,0,100,100))
    else:
        pygame.draw.rect(gamedisplay,(255, 107, 15),(Display_x-401,0,100,100))
    Font = pygame.font.SysFont("Arial",15,True)    
    text = Font.render("Power Click",1,(0,0,0))
    gamedisplay.blit(text,(Display_x-400,0))

    Font = pygame.font.SysFont("Arial",15,True)
    text = Font.render("Price: "+ str(int(New_Power_Click_Price//1)),1,black)
    gamedisplay.blit(text,(Display_x-400,15))

    Font = pygame.font.SysFont("Arial",40,True)
    text = Font.render(""+ str(int(Power_True)),1,white)
    gamedisplay.blit(text,(Display_x-360,40))
    
#Colour
black = (0,0,0)
white = (255,255,255)
bright_red = (255,0,0)
red = (255, 186, 186)
orange = (255, 107, 15)
bright_green = (0,255,0)
bright_blue = (0,0,255)

#Cookie
CookieIMG = pygame.image.load("Cookie.png")

def Cookie(x,y):
    gamedisplay.blit(CookieIMG,(x,y))


x = ((Display_x / 5) - 131)
y = ((Display_y / 2) - 131)

#Game Loop
crashed = False
clock = pygame.time.Clock()
start = time.time()
while not crashed:
    
    Mouse = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            crashed = True
            Data()
            pickle.dump(Data,open("Data","wb"))
            

        if event.type == pygame.MOUSEBUTTONDOWN:
            if math.sqrt((Mouse[0]-(Display_x/5))**2 + (Mouse[1]-(Display_y/2)) **2) < 131:
                    Cookies+=2**Power_True


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                wipe()
                
            
#Clicker Store
    if Display_x > Mouse[0] > Display_x-300 and 201 > Mouse[1] > 101:
        if Cookies >= New_Clicker_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
                Clickers+=1
                Cookies -= New_Clicker_Price//1
                New_Clicker_Price = Clicker_Price * ((1+(1/5)) ** Clickers)
                Total_Clickers_CPS = Clickers * Clicker_CPS
                Change_CPS()
                
                    
#Grandma Store  
    if Display_x > Mouse[0] > Display_x-300 and 302 > Mouse[1] > 202:
        if Cookies >= New_Grandma_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
            Grandmas+=1
            Cookies -= New_Grandma_Price//1
            New_Grandma_Price = Grandma_Price * ((1+(1/5)) ** Grandmas)
            Total_Grandmas_CPS = Grandmas * Grandma_CPS
            Change_CPS()

#Farm Store
    if Display_x > Mouse[0] > Display_x-300 and 403 > Mouse[1] > 303:
        if Cookies >= New_Farm_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
            Farms+=1
            Cookies -= New_Farm_Price//1
            New_Farm_Price = Farm_Price * ((1+(1/5)) ** Farms)
            Total_Farms_CPS = Farms * Farm_CPS
            Change_CPS()

#Mine Store
    if Display_x > Mouse[0] > Display_x-300 and 504 > Mouse[1] > 404:
        if Cookies >= New_Mine_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
            Mines+=1
            Cookies -= New_Mine_Price//1
            New_Mine_Price = Mine_Price * ((1+(1/5)) ** Mines)
            Total_Mines_CPS = Mines * Mine_CPS
            Change_CPS()
#Factory Store            
    if Display_x > Mouse[0] > Display_x-300 and 605 > Mouse[1] > 505:
        if Cookies >= New_Factory_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
            Factories+=1
            Cookies -= New_Factory_Price//1
            New_Factory_Price = Factory_Price * ((1+(1/5)) ** Factories)
            Total_Factories_CPS = Factories * Factory_CPS
            Change_CPS()
#Power Click Store
    if Display_x-300 > Mouse[0] > Display_x-402 and 100 > Mouse[1] > 0:
        if Cookies >= New_Power_Click_Price//1 and event.type == pygame.MOUSEBUTTONDOWN:
            Power_True += 1
            Cookies -= New_Power_Click_Price//1
            New_Power_Click_Price = (Power_Click_Price * 4**Power_True)
            Change_CPS()

    gamedisplay.fill((52, 201, 235))   
#Border
    pygame.draw.rect(gamedisplay,(0,0,0),(Display_x/2.5-2,0,Display_x,Display_y))
    
    pygame.draw.rect(gamedisplay,(235, 64, 52),(Display_x/2.5,0,Display_x,Display_y))
#Store Border
    pygame.draw.rect(gamedisplay,(0,0,0),(Display_x-302,0,300,607))
#Store    
    pygame.draw.rect(gamedisplay,(255, 186, 186),(Display_x-300,0,300,100))
#Power Click
    pygame.draw.rect(gamedisplay,(0,0,0),(Display_x-403,0,102,102))
    Power_Click_Store()
    



    Clicker_Store()
    
    Grandma_Store()
    
    Farm_Store()
    
    Mine_Store()

    Factory_Store()
    
    Store_Text()
    Cookie(x,y)
    Cookie_Text()
    CPS_Text()
    pygame.display.update()
    stop = time.time()
    if stop-start >= 0.1:
        Cookies+=(CPS*(stop-start))
        start = time.time()
    clock.tick(20)
pygame.quit()
quit()
