import pygame
import random
import math
from math import sin
from math import cos

pygame.init()

##################
# Global Vairables
##################

# Define some colors :)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GOLD = (212, 175, 55)
GREEN = (0, 255, 0)
DARKGREEN = (70, 180, 80)
RED = (255, 0, 0)

# Open a new window
ScreenSize = (900, 660)
Screen = pygame.display.set_mode(ScreenSize)
Game = pygame.display.set_caption("Don't Get Snaked!")

# The Clock will be used to control how fast the Screen updates
Clock = pygame.time.Clock()


##################
# Classes
##################

class Trail(pygame.sprite.Sprite):

    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((18, 18))
        self.image.fill(DARKGREEN)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

class Player(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((18, 18))
        self.image.fill(RED)

    def Player(self, Screen, RotatedImage, Origin):
        self.rect = Screen.blit(RotatedImage, Origin)

    def RotateSnake(self, SnakeImg, SnakePosition, OriginPos, Angle):
        '''
        A function that finds the center (origin) of the image of the snake head and allows you to rotate it by Angle
        :param SnakeImg:
        :param SnakePosition:
        :param OriginPos:
        :param Angle:
        :return:
        '''
        # calcaulate the axis aligned bounding Box of the rotated image
        w, h = SnakeImg.get_size()
        Box = [pygame.math.Vector2(p) for p in [(0, 0), (w, 0), (w, -h), (0, -h)]]
        Box_rotate = [p.rotate(Angle) for p in Box]
        min_Box = (min(Box_rotate, key=lambda p: p[0])[0], min(Box_rotate, key=lambda p: p[1])[1])
        max_Box = (max(Box_rotate, key=lambda p: p[0])[0], max(Box_rotate, key=lambda p: p[1])[1])

        # calculate the translation of the Pivot
        Pivot = pygame.math.Vector2(OriginPos[0], -OriginPos[1])
        Pivot_rotate = Pivot.rotate(Angle)
        Pivot_move = Pivot_rotate - Pivot

        # calculate the upper left Origin of the rotated image
        Origin = (SnakePosition[0] - OriginPos[0] + min_Box[0] - Pivot_move[0],
                  SnakePosition[1] - OriginPos[1] - max_Box[1] + Pivot_move[1])

        # get a rotated image
        RotatedImage = pygame.transform.rotate(SnakeImg, Angle)

        return RotatedImage, Origin

    def Direction(self, Direction):
        Direction = Direction % 360
        if Direction == 0:
            MoveDirction = (0, Speed)
            return MoveDirction
        elif Direction == 90:
            MoveDirction = (Speed, 0)
            return MoveDirction
        elif Direction == 180:
            MoveDirction = (0, -Speed)
            return MoveDirction
        elif Direction == 270:
            MoveDirction = (-Speed, 0)
            return MoveDirction

# Nice class to hold a wall rect
class Wall(object):

    def __init__(self, x, y):
        Walls.append(self)
        self.rect = pygame.Rect(x, y, 45, 45)

##################
# Variables
##################

XMove = 0
YMove = 2

SnakeImg = pygame.image.load("head.png")
w, h = SnakeImg.get_size()

Angle = 0

Speed = 4

MoveDirction1 = (0, Speed)

Level = 1

# Holds the level layout in a list of strings.
Level1 = [
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000  E",
    "00000000000000000  E",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000S00",
    "00                00",
    "00                00",
    "00  0000000000000000",
    "00  0000000000000000",
]

Level2 = [
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000  E",
    "00000000000000000  E",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000 00",
    "00000000000000000S00",
    "00                00",
    "00                00",
    "00  0000000000000000",
    "00  0000000000000000",
]

Levels = [Level1, Level2]

Walls = []
Map = []

##################
# Main Program
##################

CarryOn = True  # The loop will carry on until the user exit the game (e.g. clicks the close button).
Player1 = Player()
AllTrails = pygame.sprite.Group()

for level in Levels:

    Speed = 4

    x = y = 0
    for row in level:
        for col in row:
            if col == "0":
                Wall(x, y)
            if col == "E":
                CompleteLevel = pygame.draw.rect(Screen, GOLD, (x, y, 45, 45))
            if col == "S":
                SpeedPower = pygame.draw.rect(Screen, WHITE, (x, y, 45, 45))
            x += 45
        y += 45
        x = 0

    x = 140
    y = 0

    CarryOn = True

    while CarryOn:
        # --- Main event loop
        for event in pygame.event.get():  # User did something
            # print(event)
            if event.type == pygame.QUIT:  # If user clicked close
                CarryOn = False  # Flag that we are done so we exit this loop
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if Angle != 180:
                        Angle = 0
                        MoveDirction1 = Player().Direction(Angle)
                elif event.key == pygame.K_RIGHT:
                    if Angle != 90:
                        Angle = 270
                        MoveDirction1 = Player().Direction(Angle)  # Returns (x, y) MoveDirction
                elif event.key == pygame.K_DOWN:
                    if Angle != 0:
                        Angle = 180
                        MoveDirction1 = Player().Direction(Angle)
                elif event.key == pygame.K_LEFT:
                    if Angle != 270:
                        Angle = 90
                        MoveDirction1 = Player().Direction(Angle)


        for Block in Walls:
            Map.append(pygame.draw.rect(Screen, RED, Block.rect))

        x = (x - MoveDirction1[0]) % (ScreenSize[0])
        y = (y - MoveDirction1[1]) % (ScreenSize[1])

        Trail1 = Trail(x, y)
        AllTrails.add(Trail1)
        AllTrails.draw(Screen)

        SnakePosition = (x, y)
        Rotate = Player1.RotateSnake(SnakeImg, SnakePosition, (w / 2, h / 2), Angle) # Returns the rotated SnakeImg and the center (Origin) of that image
        Player1.Player(Screen, Rotate[0], Rotate[1])

        for i in Map:
            if Player1.rect.colliderect(i):
                x = 140
                y = 0
                AllTrails.empty()
                print(AllTrails.sprites())

        if Player1.rect.colliderect(SpeedPower):
            Speed = 10
            MoveDirction1 = Player().Direction(Angle)
            print(Speed)

        if Player1.rect.colliderect(CompleteLevel):
            Walls = []
            Map = []
            Screen.fill(BLACK)
            Level = 2
            CarryOn = False

        # Display changes
        pygame.display.flip()

        # --- Limit to 60 frames per second
        Clock.tick(60)

# Once we have exited the main program loop we can stop the game engine:
pygame.quit()
