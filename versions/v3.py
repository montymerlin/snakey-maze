import pygame
import random
import math
from math import sin
from math import cos

pygame.init()

# Define some colors :)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 0)
GREEN = (0, 255, 0)
DARKGREEN = (70, 180, 80)
RED = (255, 0, 0)

# Open a new window
ScreenSize = (800, 500)
screen = pygame.display.set_mode(ScreenSize)
Game = pygame.display.set_caption("Don't Get Snaked!")

# The Clock will be used to control how fast the screen updates
Clock = pygame.time.Clock()

class Snake(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((10, 10))
        self.rect = self.image.get_rect()

    def update(self, x, y):
        self.rect.center = (x, y)


class Trail(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((23, 23))
        self.image.fill(DARKGREEN)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)


def blitRotate(surf, image, pos, originPos, angle):
    # calcaulate the axis aligned bounding box of the rotated image
    w, h       = image.get_size()
    box        = [pygame.math.Vector2(p) for p in [(0, 0), (w, 0), (w, -h), (0, -h)]]
    box_rotate = [p.rotate(angle) for p in box]
    min_box    = (min(box_rotate, key=lambda p: p[0])[0], min(box_rotate, key=lambda p: p[1])[1])
    max_box    = (max(box_rotate, key=lambda p: p[0])[0], max(box_rotate, key=lambda p: p[1])[1])

    # calculate the translation of the pivot
    pivot        = pygame.math.Vector2(originPos[0], -originPos[1])
    pivot_rotate = pivot.rotate(angle)
    pivot_move   = pivot_rotate - pivot

    # calculate the upper left origin of the rotated image
    origin = (pos[0] - originPos[0] + min_box[0] - pivot_move[0], pos[1] - originPos[1] - max_box[1] + pivot_move[1])

    # get a rotated image
    rotated_image = pygame.transform.rotate(image, angle)

    # rotate and blit the image
    surf.blit(rotated_image, origin)

#x = random.randint(0, ScreenSize[0])
#y = random.randint(0, ScreenSize[1])
x = 100
y = 100

AllTrails = pygame.sprite.Group()  # A collection of all the sprites
AllSnakes = pygame.sprite.Group()  # A collection of all the sprites

Player1 = Snake()
AllSnakes.add(Player1)

Velocity = 1

image = pygame.image.load("snake_head.png")
w, h = image.get_size()

angle = 0

# -------- Main Program Loop -----------
CarryOn = True # The loop will carry on until the user exit the game (e.g. clicks the close button).
while CarryOn:
    # --- Main event loop
    for event in pygame.event.get():  # User did something
        #print(event)
        if event.type == pygame.QUIT:  # If user clicked close
            CarryOn = False  # Flag that we are done so we exit this loop
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                angle += 10
            elif event.key == pygame.K_RIGHT:
                angle -= 10


    screen.fill(BLACK)

    Trail1 = Trail()
    AllTrails.add(Trail1)
    AllTrails.draw(screen)

    y = (y - Velocity) % (ScreenSize[1])  # Increase the y position by 1 each time, within the screensize

    AllSnakes.update(x, y)
    AllSnakes.draw(screen)

    pos = (screen.get_width() / 2, screen.get_height() / 2)
    pos = (x, y)

    blitRotate(screen, image, pos, (w / 2, h / 2), angle)

    pygame.display.flip()

    # --- Limit to 60 frames per second
    Clock.tick(60)

# Once we have exited the main program loop we can stop the game engine:
pygame.quit()