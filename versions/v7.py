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
BLUE = (0, 0, 0)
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
        self.image = pygame.Surface((23, 23))
        self.image.fill(DARKGREEN)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

class Player(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((23, 23))
        self.image.fill(RED)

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

    def Player(self, Screen, RotatedImage, Origin):
        Screen.blit(self.image, (x-11,y-11))
        Screen.blit(RotatedImage, Origin)

    def DrawTrail(self):
        AllTrails.add(Trail1)
        AllTrails.draw(Screen)

class Snake1(Player):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)

    def Direction(Direction):
        Direction = Direction % 360
        if Direction == 0:
            MoveDirction = (0, 2)
            return MoveDirction
        elif Direction == 90:
            MoveDirction = (2, 0)
            return MoveDirction
        elif Direction == 180:
            MoveDirction = (0, -2)
            return MoveDirction
        elif Direction == 270:
            MoveDirction = (-2, 0)
            return MoveDirction

# Nice class to hold a wall rect
class Wall(object):

    def __init__(self, pos):
        walls.append(self)
        self.rect = pygame.Rect(pos[0], pos[1], 30, 30)

##################
# Variables
##################

# Collect all trails into a group
AllTrails = pygame.sprite.Group()

XMove = 0
YMove = 2

SnakeImg = pygame.image.load("nothing.png")
w, h = SnakeImg.get_size()

Angle = 0

MoveDirction1 = (0,1)
MoveDirction2 = (0,1)

Level = 1

# Holds the level layout in a list of strings.
level = [
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "00000000                    EE",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
]

level = [
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "000000000000000000000000000000",
    "00000000                    EE",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
    "0000      00000000000000000000",
    "0000  000000000000000000000000",
    "0000  000000000000000000000000",
    "0000  000000000000000000000000",
    "0000  000000000000000000000000",
    "0000      00000000000000000000",
    "0000      00000000000000000000",
    "00000000  00000000000000000000",
    "00000000  00000000000000000000",
]

walls = []
walls2 = []

x = y = 0
for row in level:
    for col in row:
        if col == "0":
            Wall((x, y))
        if col == "E":
            CompleteLevel = pygame.draw.rect(Screen, BLUE, (x, y, 16, 16))
        x += 30
    y += 30
    x = 0

'''
# Random coordinates for the starting position of a player
StartPos = (random.randint(0, ScreenSize[0]), random.randint(0, ScreenSize[1]))
x = StartPos[0]
y = StartPos[1]
'''
x = 270
y = 0

##################
# Main Program
##################

CarryOn = True  # The loop will carry on until the user exit the game (e.g. clicks the close button).

while CarryOn:
    # --- Main event loop
    for event in pygame.event.get():  # User did something
        # print(event)
        if event.type == pygame.QUIT:  # If user clicked close
            CarryOn = False  # Flag that we are done so we exit this loop
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if Angle != 180:
                    Angle = 0
                    MoveDirction1 = Snake1.Direction(Angle)
            elif event.key == pygame.K_RIGHT:
                if Angle != 90:
                    Angle = 270
                    MoveDirction1 = Snake1.Direction(Angle)  # Returns (x, y) MoveDirction
            elif event.key == pygame.K_DOWN:
                if Angle != 0:
                    Angle = 180
                    MoveDirction1 = Snake1.Direction(Angle)
            elif event.key == pygame.K_LEFT:
                if Angle != 270:
                    Angle = 90
                    MoveDirction1 = Snake1.Direction(Angle)


    for wall in walls:
        walls2.append(pygame.draw.rect(Screen, RED, wall.rect))

    x = (x - MoveDirction1[0]) % (ScreenSize[0])
    y = (y - MoveDirction1[1]) % (ScreenSize[1])

    SnakePosition = (x, y)
    Player1 = Player()
    Trail1 = Trail(x, y)

    for i in walls2:
        if Trail1.rect.colliderect(i):
            x = 270
            y = 0

    Player1.DrawTrail()
    Rotate = Player1.RotateSnake(SnakeImg, SnakePosition, (w / 2, h / 2), Angle)
    Player1.Player(Screen, Rotate[0], Rotate[1])

    # Display changes
    pygame.display.flip()

    # --- Limit to 60 frames per second
    Clock.tick(60)

# Once we have exited the main program loop we can stop the game engine:
pygame.quit()
