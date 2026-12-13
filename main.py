
import pygame
import sys
import random
import asyncio


pygame.init()

SW, SH = 800, 800

FONT = pygame.font.Font("thefont.ttf", 30)
crankedFONTfile = "thefont.ttf"
crankedFONT = pygame.font.Font("thefont.ttf", 100)
screen = pygame.display.set_mode((SW, SH))
pygame.display.set_caption("WATT THE HECK?!")
clock = pygame.time.Clock()
BLOCK_SIZE = 50
moveleft = -50
cranked = False
crankedwait = 0
lightup = False

async def wait(ms):
    end = pygame.time.get_ticks() + ms
    while pygame.time.get_ticks() < end:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        await asyncio.sleep(1/60)

class Snake:

    def __init__(self):
        self.x, self.y = BLOCK_SIZE, BLOCK_SIZE
        self.xdir, self.ydir = 1, 0
        self.head = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.body = [pygame.Rect(self.x-BLOCK_SIZE, self.y, BLOCK_SIZE, BLOCK_SIZE)]
        self.dead = False
        self.head_image = pygame.image.load("eel_head.png").convert_alpha()
        self.head_image = pygame.transform.scale(self.head_image, (BLOCK_SIZE, BLOCK_SIZE))
        self.body_image = pygame.image.load("eel_body.png").convert_alpha()
        self.body_image = pygame.transform.scale(self.body_image, (BLOCK_SIZE, BLOCK_SIZE))

    async def update(self):


        for square in self.body:

            if self.head.x == square.x and self.head.y == square.y:
                self.dead = True
            if self.head.x not in range(-300, 1100) or self.head.y not in range(-300, 1100):
                self.dead = True

        if self.dead:
            crankedFONT = pygame.font.Font(crankedFONTfile, 65)
            screen.fill("black")
            loseLine = crankedFONT.render("SHORT CIRCUITED", True, "red")
            loseLine_rect = loseLine.get_rect(center=(SW//2, SH//2))
            crankedFONT = pygame.font.Font(crankedFONTfile, 50)
            loseLine2 = crankedFONT.render("wattage cranked", True, "yellow")
            loseLine_rect2 = loseLine2.get_rect(center=(SW//2, 500))
            loseLine3 = crankedFONT.render(f"TO {round(watts, 2)}", True, "white")
            loseLine_rect3 = loseLine3.get_rect(center=(SW//2, 600))
            screen.blit(loseLine,loseLine_rect)

            screen.blit(loseLine2,loseLine_rect2)
            screen.blit(loseLine3,loseLine_rect3)
            pygame.display.update()
            await wait(5000)
            pygame.quit()
            sys.exit()
        self.body.append(self.head)
        for i in range(len(self.body)-1):
            self.body[i].x = self.body[i+1].x
            self.body[i].y = self.body[i+1].y
        self.head.x += self.xdir * BLOCK_SIZE
        self.head.y += self.ydir * BLOCK_SIZE
        self.body.remove(self.head)

class Apple:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("spark.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global apple
            apple = Apple()

class Apple2:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("spark.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global apple2
            apple2 = Apple2()

class Apple3:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("spark.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global apple3
            apple3 = Apple3()

def drawGrid(color):

    for x in range(0, SW, BLOCK_SIZE):
        for y in range(0, SH, BLOCK_SIZE):
            rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(screen, color, rect, 1)

appleINTERVAL = 0.5
resistorINTERVAL = 1
batteryINTERVAL = 0.25
capacitorINTERVAL = 0.4
switchINTERVAL = 0.8
fuseINTERVAL = 1
groundINTERVAL = 1.2
bulbINTERVAL = 0.6
deathINTERVAL = 1.8
appleTIMER = 0
resistorTIMER = 0
batteryTIMER = 0
capacitorTIMER = 0
switchTIMER = 0
fuseTIMER = 0
groundTIMER = 0
bulbTIMER = 0
deathTIMER = 0


def redrawGrid():
    global left, moveleft, appleTIMER, resistorTIMER, batteryTIMER, capacitorTIMER, switchTIMER, fuseTIMER, groundTIMER, bulbTIMER, deathTIMER
    for x in range(0, SW, BLOCK_SIZE):
        for y in range(0, SH, BLOCK_SIZE):
            rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(screen, "#3c3c3b", rect, 1)
    if left == True:
        appleTIMER += 0.5
        resistorTIMER += 0.5
        batteryTIMER += 0.5
        capacitorTIMER += 0.5
        switchTIMER += 0.5
        fuseTIMER += 0.5
        groundTIMER +=0.5
        bulbTIMER += 0.5
        deathTIMER += 0.5

        if appleTIMER >= appleINTERVAL:
            apple.previous_rect = apple.rect.copy()
            apple.rect.x += moveleft
            apple.x += moveleft
            apple2.previous_rect = apple2.rect.copy()
            apple2.rect.x += moveleft
            apple2.x += moveleft
            apple3.previous_rect = apple3.rect.copy()
            apple3.rect.x += moveleft
            apple3.x += moveleft
            appleTIMER = 0

        if resistorTIMER >= resistorINTERVAL:
            resistor.previous_rect = resistor.rect.copy()
            resistor.rect.x += moveleft
            resistor.x += moveleft
            resistorTIMER = 0

        if batteryTIMER >= batteryINTERVAL and batterychoice == 1:
            battery.previous_rect = battery.rect.copy()
            battery.rect.x += moveleft
            battery.x += moveleft
            batteryTIMER = 0

        if capacitorTIMER >= capacitorINTERVAL and capacichoice == 1:
            capacitor.previous_rect = capacitor.rect.copy()
            capacitor.rect.x += moveleft
            capacitor.x += moveleft
            capacitorTIMER = 0

        if switchTIMER >= switchINTERVAL and switchchoice == 1:
            switch.previous_rect = switch.rect.copy()
            switch.rect.x += moveleft
            switch.x += moveleft
            switchTIMER = 0

        if fuseTIMER >= fuseINTERVAL and fusechoice == 1:
            fuse.previous_rect = fuse.rect.copy()
            fuse.rect.x += moveleft
            fuse.x += moveleft
            fuseTIMER = 0

        if groundTIMER >= groundINTERVAL and groundchoice ==1:
            ground.previous_rect = ground.rect.copy()
            ground.rect.x += moveleft
            ground.x += moveleft
            groundTIMER = 0
        if bulbTIMER >= bulbINTERVAL and bulbchoice ==1:
            bulb.previous_rect = bulb.rect.copy()
            bulb.rect.x += moveleft
            bulb.x += moveleft
            bulbTIMER = 0
        if deathTIMER >= deathINTERVAL and  deathchoice == 1:
            death.previous_rect = death.rect.copy()
            death.rect.x += moveleft
            death.x += moveleft
            deathTIMER = 0
class Resistor:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("resistor.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global resistor
            resistor = Resistor()

class Battery:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("battery.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global batterychoice
            batterychoice = random.randint(1, 80)
            global battery
            battery = Battery()

class Capacitor:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("capacitor.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global capacichoice
            capacichoice = random.randint(1, 50)
            global capacitor
            capacitor = Capacitor()

class Switch:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("switch.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global switchchoice
            switchchoice = random.randint(1 ,40)
            global switch
            switch = Switch()

class Fuse:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("fuse.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global fusechoice
            fusechoice = random.randint(1 ,30)
            global fuse
            fuse = Fuse()

class Ground:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("ground.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global groundchoice
            groundchoice = random.randint(1 ,100)
            global ground
            ground = Ground()

class Bulb:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("bulb.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global bulbchoice
            bulbchoice = random.randint(1 ,5)
            global bulb
            bulb = Bulb()

class Death:

    def __init__(self):
        global moveleft
        if moveleft == -BLOCK_SIZE:
            self.x = 800//BLOCK_SIZE * BLOCK_SIZE
        else:
            self.x = 0//BLOCK_SIZE * BLOCK_SIZE
        self.y = random.randint(0, SH)//BLOCK_SIZE * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.previous_rect = self.rect.copy()
        self.image = pygame.image.load("death.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (BLOCK_SIZE, BLOCK_SIZE))

    def update(self):
        screen.blit(self.image, self.rect)
        if self.x not in range(0, SW) or self.y not in range(0, SH):
            global deathchoice
            deathchoice = random.randint(1 ,200)
            global death
            death = Death()

def help():
    global lightup
    if lightup == True:
        helpcolor = "black"
    else:
        helpcolor = "white"
    help1 = FONT.render(f"Use arrow keys to move", True, helpcolor)
    help_rect1 = help1.get_rect(center=(SW//2, SH//10))
    help2 = FONT.render(f"Press 'P' to pause", True, helpcolor)
    help_rect2 = help2.get_rect(center=(SW//2, SH//10 + 30))
    help3 = FONT.render(f"Collect the 'sparks' to progress", True, helpcolor)
    help_rect3 = help3.get_rect(center=(SW//2, SH//10 + 60))
    help4 = FONT.render(f"The orange resistors decrease your voltage", True, helpcolor)
    help_rect4 = help4.get_rect(center=(SW//2, SH//10 + 90))
    help5 = FONT.render(f"The green battery increases your voltage", True, helpcolor)
    help_rect5 = help5.get_rect(center=(SW//2, SH//10 + 120))
    help6 = FONT.render(f"The blue capacitor gives a boost", True, helpcolor)
    help_rect6 = help6.get_rect(center=(SW//2, SH//10 + 150))
    help7 = FONT.render(f"The purple switch reverses the direction", True, helpcolor)
    help_rect7 = help7.get_rect(center=(SW//2, SH//10 + 180))
    help8 = FONT.render(f"The grey fuse shortens the eel", True, helpcolor)
    help_rect8 = help8.get_rect(center=(SW//2, SH//10 + 210))
    help9 = FONT.render(f"The brown ground dumps all volts", True, helpcolor)
    help_rect9 = help9.get_rect(center=(SW//2, SH//10 + 240))
    help10 = FONT.render(f"The pink bulb lights things up", True, helpcolor)
    help_rect10 = help10.get_rect(center=(SW//2, SH//10 + 270))
    screen.blit(help1, help_rect1)
    screen.blit(help2, help_rect2)
    screen.blit(help3, help_rect3)
    if amps > 2:
        screen.blit(help4, help_rect4)
        if amps > 3:
            screen.blit(help5, help_rect5)
            if amps > 4:
                screen.blit(help6, help_rect6)
                if amps > 5:
                    screen.blit(help7, help_rect7)
                    if amps > 6:
                        screen.blit(help8, help_rect8)
                        if amps > 7:
                            screen.blit(help9,help_rect9)
                            if amps > 8:
                                screen.blit(help10,help_rect10)

async def main():

    global amps, batterychoice, capacichoice, switchchoice, fusechoice, groundchoice, bulbchoice, deathchoice
    global boosttime, boost, volts, watts, score1, score_rect1, score2, score_rect2, score3, score_rect3
    global amptime, apple, apple2, apple3, resistor, battery, capacitor, switch, fuse, ground, bulb, death
    global left, pause, cranked, crankedwait, lightup, moveleft
    global appleINTERVAL, resistorINTERVAL, batteryINTERVAL, capacitorINTERVAL, switchINTERVAL, fuseINTERVAL, groundINTERVAL, bulbINTERVAL, deathINTERVAL

    amps = 1
    batterychoice = random.randint(1, 80)
    capacichoice = random.randint(1, 15)
    switchchoice = random.randint(1 ,40)
    fusechoice = random.randint(1,30)
    groundchoice = random.randint(1,100)
    bulbchoice = random.randint(1,5)
    deathchoice = random.randint(1,200)

    help()
    pygame.display.update()
    await wait(4000)

    boosttime = 0
    boost = False
    volts=1
    score1= FONT.render("Volts: 1", True, "white")
    score_rect1 = score1.get_rect(center=(SW//8, SH//20))

    amptime = 0
    score2= FONT.render("Amps: 1", True, "white")
    score_rect2 = score2.get_rect(center=(SW//2, SH//20))

    watts = volts * amps
    score3 = FONT.render(f"Watts: {round(watts, 2)}", True, "white")
    score_rect3 = score3.get_rect(center=(SW//1.25, SH//20))

    drawGrid("#3c3c3b")


    snake = Snake()
    global apple
    apple = Apple()
    global apple2
    apple2 = Apple2()
    global apple3
    apple3 = Apple3()

    global resistor
    resistor = Resistor()
    global battery
    battery = Battery()
    global capacitor
    capacitor = Capacitor()
    global switch
    switch = Switch()
    global fuse
    fuse = Fuse()
    global ground
    ground = Ground()
    global bulb
    bulb = Bulb()
    global death
    death = Death()
    left = False
    pause = False

    while pause == False:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pause = True

                if event.key == pygame.K_UP and snake.ydir != 1:
                    snake.xdir, snake.ydir = 0, -1
                    left = True
                elif event.key == pygame.K_DOWN and snake.ydir != -1:
                    snake.xdir, snake.ydir = 0, 1
                    left = True
                elif event.key == pygame.K_LEFT and snake.xdir != 1:
                    snake.xdir, snake.ydir = -1, 0
                    left = True
                elif event.key == pygame.K_RIGHT and snake.xdir != -1:
                    snake.xdir, snake.ydir = 1, 0

                    left = True

        previous_head = snake.head.copy()

        await snake.update()
        if lightup == True:
            screen.fill("white")
        else:
            screen.fill("black")
        redrawGrid()
        if snake.xdir == 1:
            head_angle = 0
        elif snake.xdir == -1:
            head_angle = 180
        elif snake.ydir == -1:
            head_angle = 90
        else:
            head_angle = -90
        rotated_head = pygame.transform.rotate(snake.head_image, head_angle)
        head_pos = rotated_head.get_rect(center=snake.head.center)
        screen.blit(rotated_head, head_pos)
        apple.update()
        if amps > 3:
            apple2.update()
            if batterychoice == 1:
                battery.update()
            else:
                if cranked == True:
                    batterychoice = random.randint(1, 10)
                else:
                    batterychoice = random.randint(1, 80)
        if amps > 6:
            apple3.update()
        if amps >2:
            resistor.update()
        if amps > 4:
            if capacichoice == 1:
                capacitor.update()
            else:
                if cranked == True:
                    capacichoice = random.randint(1, 5)
                else:
                    capacichoice = random.randint(1, 15)

        if amps > 5:
            if switchchoice == 1:
                switch.update()
            else:
                if cranked == True:
                    switchchoice = random.randint(1,10)
                else:
                    switchchoice = random.randint(1 ,40)
        if amps > 6:
            if fusechoice == 1:
                fuse.update()
            else:
                if cranked == True:
                    fusechoice = random.randint(1,10)
                else:
                    fusechoice = random.randint(1,30)
        if amps > 7:
            if groundchoice == 1:
                ground.update()
            else:
                groundchoice = random.randint(1,100)
        if amps > 8:
            if bulbchoice == 1:
                bulb.update()
            else:
                bulbchoice = random.randint(1,5)
        if watts > 500:
            if deathchoice == 1:
                death.update()
            else:
                if watts > 900:
                    deathchoice = random.randint(1,100)
                else:
                    deathchoice = random.randint(1,200)
        boosttime += 1

        if boosttime == 10 and boost == True:
            boost = False
            boosttime = 0
        amptime += 1
        if cranked == False:
            if amptime == 40 and amps < 10 :
                amps += 0.5
                amptime = 0
        elif cranked == True and amptime == 30:
            amps += 0.5
            amptime = 0
        if volts < 0:
            volts = 0
        if volts > 10 and cranked == False:
            volts = 10.0
        if amps >= 10 and volts >= 10:
            if cranked == False:
                pause = True
        if cranked == True:
            if amps <=10:
                amps = 11
            if volts <= 10:
                volts = 11
        if watts >=1000:
            crankedFONT = pygame.font.Font(crankedFONTfile, 100)
            screen.fill("black")
            winLine = crankedFONT.render("YOU WIN", True, "green")
            winLine_rect = winLine.get_rect(center=(SW//2, SH//2))
            crankedFONT = pygame.font.Font(crankedFONTfile, 50)
            winLine2 = crankedFONT.render("wattage cranked", True, "yellow")
            winLine_rect2 = winLine2.get_rect(center=(SW//2, 500))
            winLine3 = crankedFONT.render("TO MAX", True, "red")
            winLine_rect3 = winLine3.get_rect(center=(SW//2, 600))
            screen.blit(winLine,winLine_rect)
            screen.blit(winLine2,winLine_rect2)
            screen.blit(winLine3,winLine_rect3)
            pygame.display.update()
            await wait(5000)
            pygame.quit()
            sys.exit()

        if cranked == False:
            score1 = FONT.render(f"Volts: {round(volts, 2)}", True, "white")
            screen.blit(score1, score_rect1)

            score2 = FONT.render(f"Amps: {amps}", True, "white")
            screen.blit(score2, score_rect2)

        watts = volts * amps
        if lightup == True:
            score3 = FONT.render(f"Watts: {round(watts, 2)}", True, "black")
        else:
            score3 = FONT.render(f"Watts: {round(watts, 2)}", True, "white")
        screen.blit(score3, score_rect3)

        for square in snake.body:
            screen.blit(snake.body_image, square)

        if (snake.head.colliderect(apple.rect) or snake.head.colliderect(apple.previous_rect) or previous_head.colliderect(apple.rect)):
            drawGrid("#1C8F23")
            apple = Apple()
            volts += 0.25
            if len(snake.body) < 7:
                snake.body.append(pygame.Rect(snake.body[-1].x, snake.body[-1].y, BLOCK_SIZE, BLOCK_SIZE))

        if amps > 3 and (snake.head.colliderect(apple2.rect) or snake.head.colliderect(apple2.previous_rect) or previous_head.colliderect(apple2.rect)):
            drawGrid("#1C8F23")
            apple2 = Apple2()
            volts += 0.25
            if len(snake.body) < 7:
                snake.body.append(pygame.Rect(snake.body[-1].x, snake.body[-1].y, BLOCK_SIZE, BLOCK_SIZE))

        if amps > 6 and (snake.head.colliderect(apple3.rect) or snake.head.colliderect(apple3.previous_rect) or previous_head.colliderect(apple3.rect)):
            drawGrid("#1C8F23")
            apple3 = Apple3()
            volts += 0.25
            if len(snake.body) < 7 :
                snake.body.append(pygame.Rect(snake.body[-1].x, snake.body[-1].y, BLOCK_SIZE, BLOCK_SIZE))

        if amps > 2 and (snake.head.colliderect(resistor.rect) or snake.head.colliderect(resistor.previous_rect) or previous_head.colliderect(resistor.rect)):

            resistor = Resistor()

            drawGrid("#6F1A1A")
            volts -= 1
            if len(snake.body) > 1:
                snake.body.pop()

        if batterychoice ==1 and (amps > 3) and (snake.head.colliderect(battery.rect) or snake.head.colliderect(battery.previous_rect) or previous_head.colliderect(battery.rect)):
            if cranked == False:
                batterychoice = random.randint(1, 80)
            else:
                batterychoice = random.randint(1, 10)
            battery = Battery()
            drawGrid("#1C8F23")
            volts += 2
            if len(snake.body) < 7 and cranked == False:
                snake.body.append(pygame.Rect(snake.body[-1].x, snake.body[-1].y, BLOCK_SIZE, BLOCK_SIZE))
            elif cranked == True:
                snake.body.append(pygame.Rect(snake.body[-1].x, snake.body[-1].y, BLOCK_SIZE, BLOCK_SIZE))

        if capacichoice ==1 and (amps > 4) and (snake.head.colliderect(capacitor.rect) or snake.head.colliderect(capacitor.previous_rect) or previous_head.colliderect(capacitor.rect)):
            if cranked == False:
                capacichoice = random.randint(1, 15)
            else:
                capacichoice = random.randint(1, 5)
            capacitor = Capacitor()
            boosttime = 0
            drawGrid("#6f1a1a")
            boost = True


        if switchchoice ==1 and (amps > 5) and (snake.head.colliderect(switch.rect) or snake.head.colliderect(switch.previous_rect) or previous_head.colliderect(switch.rect)):
            if cranked == False:
                switchchoice = random.randint(1 ,40)
            else:
                switchchoice = random.randint(1 ,3)
            switch = Switch()
            drawGrid("#6f1a1a")
            moveleft = -moveleft

        if fusechoice ==1 and (amps > 6) and (snake.head.colliderect(fuse.rect) or snake.head.colliderect(fuse.previous_rect) or previous_head.colliderect(fuse.rect)):
            if cranked == False:
                fusechoice = random.randint(1,30)
            else:
                fusechoice = random.randint(1,3)
            fuse = Fuse()
            drawGrid("#1C8F23")
            if len(snake.body) > 1:
                snake.body.pop()
            if len(snake.body) > 1:
                snake.body.pop()
            for i in range(1,5):
                if len(snake.body) > 1 and cranked == True:
                    snake.body.pop()

        if groundchoice ==1 and (amps > 7) and (snake.head.colliderect(ground.rect) or snake.head.colliderect(ground.previous_rect) or previous_head.colliderect(ground.rect)):
            groundchoice = random.randint(1,100)
            drawGrid("#ff0000")
            ground = Ground()
            volts = 0

        if bulbchoice ==1 and (amps > 8) and (snake.head.colliderect(bulb.rect) or snake.head.colliderect(bulb.previous_rect) or previous_head.colliderect(bulb.rect)):
            bulbchoice = random.randint(1,5)
            drawGrid("#ff0000")
            bulb = Bulb()
            lightup = not lightup
        if deathchoice ==1 and (watts > 500) and (snake.head.colliderect(death.rect) or snake.head.colliderect(death.previous_rect) or previous_head.colliderect(death.rect)):
            deathchoice = random.randint(1,200)
            drawGrid("#ff0000")
            death = Death()
            snake.dead = True

        while pause:
            for pause_event in pygame.event.get():
                if pause_event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if pause_event.type == pygame.KEYDOWN and pause_event.key == pygame.K_p:
                    pause = False

            if amps < 10 or volts < 10:
                help()
                pygame.display.update()
            elif cranked == False:
                print(amps,volts)
                volts = 11
                amps = 11
                appleINTERVAL = 0.2
                resistorINTERVAL = 0.5
                batteryINTERVAL = 0.1
                capacitorINTERVAL = 0.2
                switchINTERVAL = 0.4
                fuseINTERVAL = 0.5
                groundINTERVAL = 1.5
                bulbINTERVAL = 0.5
                score_rect3 = score3.get_rect(center=(SW//2, SH//20))
                screen.fill('black')
                pygame.display.update()
                await wait(2000)
                cranked = True

                for i in range(1000,100,-50):
                    screen.fill('black')

                    crankedFONT = pygame.font.Font(crankedFONTfile, i)
                    crankedLine1 = crankedFONT.render("VOLTS=", True, "white")
                    crankedLine_rect1 = crankedLine1.get_rect(center=(350, 250))
                    screen.blit(crankedLine1, crankedLine_rect1)
                    pygame.display.update()
                    await asyncio.sleep(0)
                await wait(200)
                for i in range(1000,100,-50):
                    screen.fill('black')
                    screen.blit(crankedLine1, crankedLine_rect1)
                    crankedFONT = pygame.font.Font(crankedFONTfile, i)
                    crankedLine2 = crankedFONT.render("10", True, "white")
                    crankedLine_rect2 = crankedLine2.get_rect(center=(700, 250))
                    screen.blit(crankedLine2, crankedLine_rect2)
                    pygame.display.update()
                    await asyncio.sleep(0)
                await wait(200)
                for i in range(1000,100,-50):
                    screen.fill('black')
                    screen.blit(crankedLine1, crankedLine_rect1)
                    screen.blit(crankedLine2, crankedLine_rect2)
                    crankedFONT = pygame.font.Font(crankedFONTfile, i)
                    crankedLine3 = crankedFONT.render(" AMPS= ", True, "white")
                    crankedLine_rect3 = crankedLine3.get_rect(center=(350, 550))
                    screen.blit(crankedLine3, crankedLine_rect3)
                    pygame.display.update()
                    await asyncio.sleep(0)
                await wait(200)
                for i in range(1000,100,-50):
                    screen.fill('black')
                    screen.blit(crankedLine1, crankedLine_rect1)
                    screen.blit(crankedLine2, crankedLine_rect2)
                    screen.blit(crankedLine3, crankedLine_rect3)
                    crankedFONT = pygame.font.Font(crankedFONTfile, i)
                    crankedLine4 = crankedFONT.render("10", True, "white")
                    crankedLine_rect4 = crankedLine4.get_rect(center=(650, 550))
                    screen.blit(crankedLine4, crankedLine_rect4)
                    pygame.display.update()
                    await asyncio.sleep(0)
                await wait(1000)
                for i in range(1000,100,-50):
                    screen.fill('black')
                    screen.blit(crankedLine1, crankedLine_rect1)

                    screen.blit(crankedLine3, crankedLine_rect3)
                    crankedFONT = pygame.font.Font(crankedFONTfile, i)
                    crankedLine5 = crankedFONT.render("11", True, "red")
                    crankedLine_rect5 = crankedLine5.get_rect(center=(650, 550))
                    screen.blit(crankedLine5, crankedLine_rect5)
                    crankedLine6 = crankedFONT.render("11", True, "red")
                    crankedLine_rect6 = crankedLine6.get_rect(center=(700, 250))
                    screen.blit(crankedLine6, crankedLine_rect6)
                    pygame.display.update()
                    await asyncio.sleep(0)
                await wait(1000)
                crankedFONT = pygame.font.Font(crankedFONTfile, 150)

                screen.fill('black')
                crankedLine7 = crankedFONT.render("WATT", True, "white")
                crankedLine_rect7 = crankedLine7.get_rect(center=(250, 200))
                screen.blit(crankedLine7, crankedLine_rect7)
                pygame.display.update()
                await wait(800)


                crankedLine8 = crankedFONT.render("THE", True, "white")
                crankedLine_rect8 = crankedLine8.get_rect(center=(600, 400))
                screen.blit(crankedLine8, crankedLine_rect8)
                pygame.display.update()
                await wait(800)


                crankedLine8 = crankedFONT.render("HECK?!", True, "yellow")
                crankedLine_rect8 = crankedLine8.get_rect(center=(350, 650))
                screen.blit(crankedLine8, crankedLine_rect8)
                pygame.display.update()
                await wait(1000)
                crankedwait=2
                pause = False
            else:
                help()
                pygame.display.update()

            await asyncio.sleep(0.01)

        pygame.display.update()

        if crankedwait > 0:
            crankedwait-=1
            if crankedwait == 0:
                await wait(3000)

        if boost == False:
            if volts<=3:
                clock.tick(8)
            elif volts<=5:
                clock.tick(9)
            elif volts>=11:
                clock.tick(12)
            else:
                clock.tick(10)
        else:
            clock.tick(25)

        await asyncio.sleep(0)

asyncio.run(main())
