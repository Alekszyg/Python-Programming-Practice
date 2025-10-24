import pygame
pygame.init()
wn = pygame.display.set_mode((500,500))
pygame.display.set_caption("first game")
class Player():
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = 10
        self.isjump = False
        self.jumpcount = 10
        
run = True
man = Player(230,440,40,60)
while run:
    pygame.time.delay(50)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            
    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] and man.x < 460:
        man.x += man.speed

    if keys[pygame.K_LEFT] and man.x > 0:
        man.x -= man.speed
        
    if man.isjump == False:
        if keys[pygame.K_SPACE]:
            man.isjump = True
    else:
        if man.jumpcount >= -10:
            neg = 1
            if man.jumpcount < 0:
                neg = -1
            man.y -= ((man.jumpcount ** 2)/2) * neg
            man.jumpcount -=1
        else:
            man.isjump = False
            man.jumpcount = 10
            
    wn.fill((0,0,0))
    pygame.draw.rect(wn,(0,255,0),(man.x,man.y,man.width,man.height))
    pygame.display.update()


pygame.quit()
