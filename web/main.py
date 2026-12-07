import pygame
import time
import random
import math
import os  # 2026 fix: find head.png and the font next to this file
# 2026 fix: exit cleanly when the window is closed
import asyncio  # web: yield to the browser between frames

pygame.init()

# 2026 fix: load files from this folder, wherever the game is started from
HERE = os.path.dirname(os.path.abspath(__file__))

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
SCREENSIZE = (900, 660)
SCREEN = pygame.display.set_mode(SCREENSIZE)
GAME = pygame.display.set_caption("Snakey Maze")

# The CLOCK will be used to control how fast the SCREEN updates
CLOCK = pygame.time.Clock()


##################
# Classes
##################

class Player(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((18, 18))
        self.image.fill(RED)

    def Player(self, SCREEN, RotatedImage, Origin):
        self.rect = SCREEN.blit(RotatedImage, Origin)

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

    def Direction(self, Direction, Speed):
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

##################
# Functions
##################

Fonts = {}  # 2026 fix: load each font size once, not from disk every frame
# 2026 fix: the 2019 font, Gota, has no known licence, so the shared copy uses
# Righteous (SIL Open Font License); a local gota.otf is still used if present
FONTFILE = 'gota.otf' if os.path.exists(os.path.join(HERE, 'gota.otf')) else 'Righteous-Regular.ttf'

def DisplayText(Text, Position, FontSize):
    if FontSize not in Fonts:
        Fonts[FontSize] = pygame.font.Font(os.path.join(HERE, FONTFILE), FontSize)
    Font = Fonts[FontSize] # Create a font object of size 32 loading from font file
    Text = Font.render(Text, True, BLACK, RED)
    TextRect = Text.get_rect()
    TextRect.center = (Position[0], Position[1])
    SCREEN.blit(Text, TextRect)

##################
# Variables
##################

SnakeImg = pygame.image.load(os.path.join(HERE, "head.png"))  # 2026 fix: redrawn by make_head.py
w, h = SnakeImg.get_size()

# web: initialise movement in the level loop so replay uses the same starting state

# Holds the level layout in a list of strings.
Level1 = [
    "00000000000000000000",
    "00000000000000000000",
    "00EEEEEEEEEEEEEEEE00",
    "00                00",
    "00                00",
    "00                00",
    "00SSSSSSSSSSSSSSSS00",
    "00                00",
    "00                00",
    "00                00",
    "000000000   00000000",
    "00                00",
    "00            SS  00",
    "00            SS  00",
    "00                00",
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

Level3 = [
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000000000000000000",
    "00000              E",
    "0000               E",
    "0000 S00000000000000",
    "0000    000000000000",
    "000000  000000000000",
    "000000    0000000000",
    "00000000  0000000000",
    "00        0000000000",
    "00  0000000000000000",
    "00  0000000000000000",
    "00  0000000000000000",
]

Level4 = [
    "00  000000000000  00",
    "00  000000000000  00",
    "00     0     EE   00",
    "00 0 0  0 00    0 00",
    "00     0 0 00 00  00",
    "000 0 0      0  0 00",
    "00        SS     0000",
    "00 0 0 00     000000",
    "00      0000      00",
    "00 00        00   00",
    "000000000    0000000",
    "00      0   00    00",
    "00  00  00     00 00",
    "00  00      00    00",
    "00      00000000  00",
]

Level5 = [
    "00000000000000000000",
    "00000000000000000000",
    "00                00",
    "00  000000000000  00",
    "00  00        00  00",
    "00  00        00  00",
    "00  00  00    00  00",
    "00  00  00    00  00",
    "00  00  00    00  00",
    "00  00  00    00  00",
    "00EE00  00    00  000",
    "00  00  00    00  00",
    "00SS00  00000000  00",
    "00  00            00",
    "00  0000000000000000",
]

Levels = [Level1, Level2, Level3, Level4, Level5]

# 2026 fix: where the snake starts, by level number; any level not listed starts at (140, 645)
StartPositions = {5: (540, 517)}

##################
# Main Program
##################
async def main():  # web: run the game as a pygbag coroutine
    RoundStart = 0  # web: retain the original timer start on the first run
    while True:  # web: reset the run and replay from level 1
        Level=0
        Speed = 3  # web: reset speed when replaying

        ActionText = ""

        Player1 = Player()

        CarryOn = True  # The loop will carry on until the user exit the game (e.g. clicks the close button).

        for lev in Levels:

            SCREEN.fill(BLACK)
            Walls = []
            SpeedPower = []
            CompleteLevel = []

            Level += 1

            x = y = 0

            for row in lev:
                for col in row:
                    if col == "0":
                        Walls.append(pygame.draw.rect(SCREEN, RED, (x, y, 45, 45)))
                    if col == "S":
                        SpeedPower.append(pygame.draw.rect(SCREEN, WHITE, (x, y, 45, 45)))
                    if col == "E":
                        CompleteLevel.append(pygame.draw.rect(SCREEN, GOLD, (x, y, 45, 45)))
                    x += 45
                y += 45
                x = 0

            # Starting Position of Snake
            # 2026 fix: level 5 starts in the middle of its spiral. From the shared start below,
            # the exit was straight ahead, so the "Very Hard" level was won in a second.
            StartX, StartY = StartPositions.get(Level, (140, 645))
            x = StartX
            y = StartY

            # 2026 fix: start every level heading up; the last level's direction used to carry over
            Angle = 0
            MoveDirction = Player().Direction(Angle, Speed)

            CarryOn = True

            while CarryOn:
                # --- Main event loop
                for event in pygame.event.get():  # User did something
                    # print(event)
                    if event.type == pygame.QUIT:  # If user clicked close
                        pygame.quit()  # web: close pygame and leave all loops by returning
                        return  # 2026 fix: without this the loop drew on a closed window and crashed
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_UP:
                            if Angle != 180:
                                Angle = 0
                                MoveDirction = Player().Direction(Angle, Speed)
                        elif event.key == pygame.K_RIGHT:
                            if Angle != 90:
                                Angle = 270
                                MoveDirction = Player().Direction(Angle, Speed)  # Returns (x, y) MoveDirction
                        elif event.key == pygame.K_DOWN:
                            if Angle != 0:
                                Angle = 180
                                MoveDirction = Player().Direction(Angle, Speed)
                        elif event.key == pygame.K_LEFT:
                            if Angle != 270:
                                Angle = 90
                                MoveDirction = Player().Direction(Angle, Speed)

                Seconds = int((pygame.time.get_ticks() - RoundStart)/1000)  # web: time this run
                DisplayText("Time: " + str(Seconds), (SCREENSIZE[0]-60,20), 20)

                if Level == 1:
                    LevelText = "Weclome to Snakey Maze"
                    DisplayText("                                                ", (SCREENSIZE[0] / 2, 64), 30)
                    DisplayText("Level 1: The Basics", (SCREENSIZE[0] / 2, 64), 30)
                elif Level == 2:
                    LevelText = "Level 2: Tight Speedy Sqeeze"
                elif Level == 3:
                    LevelText = "Level 3: A Little More Tricky"
                elif Level == 4:
                    LevelText = "Level 4: Inside The Box"
                elif Level == 5:
                    LevelText = "Final Level: Very Hard"


                DisplayText(LevelText, (SCREENSIZE[0]/2, 23), 35)

                x = (x - MoveDirction[0]) % (SCREENSIZE[0])
                y = (y - MoveDirction[1]) % (SCREENSIZE[1])

                SnakePosition = (x, y)
                Rotate = Player1.RotateSnake(SnakeImg, SnakePosition, (w / 2, h / 2), Angle) # Returns the rotated SnakeImg and the center (Origin) of that image
                Player1.Player(SCREEN, Rotate[0], Rotate[1])

                for square in Walls:
                    if Player1.rect.colliderect(square):
                        x = StartX  # 2026 fix: back to this level's start (was always 140, 630)
                        y = StartY - 15
                        Speed = 3
                        Angle = 0
                        MoveDirction = Player().Direction(Angle, Speed)
                        # 2026 restore: as the December 2019 report describes, a crash wipes
                        # the old trail and redraws the map, so only the current go shows
                        SCREEN.fill(BLACK)
                        for Rect in Walls:
                            pygame.draw.rect(SCREEN, RED, Rect)
                        for Rect in SpeedPower:
                            pygame.draw.rect(SCREEN, WHITE, Rect)
                        for Rect in CompleteLevel:
                            pygame.draw.rect(SCREEN, GOLD, Rect)

                for square in SpeedPower:
                    if Player1.rect.colliderect(square):
                        DisplayText("                                           ", (SCREENSIZE[0] / 2, 64), 30)
                        DisplayText("Speeeeeed!", (SCREENSIZE[0] / 2, 64), 30)
                        Speed = 6
                        MoveDirction = Player().Direction(Angle, Speed)

                for square in CompleteLevel:
                    if Player1.rect.colliderect(square):
                        Walls = []
                        Map = []
                        Speed = 3
                        MoveDirction = Player().Direction(Angle, Speed)
                        CarryOn = False # Flag that we are done with this level so we exit this loop and load the next level

                # Display changes
                pygame.display.flip()

                # --- Limit to 60 frames per second
                CLOCK.tick(60)
                await asyncio.sleep(0)  # web: let the browser present the frame and handle events

        # 2026 addition: an end screen, so finishing the last level doesn't look like a crash
        SCREEN.fill(BLACK)
        DisplayText("You escaped Snakey Maze!", (SCREENSIZE[0] / 2, SCREENSIZE[1] / 2 - 30), 40)
        DisplayText("Time: " + str(int((pygame.time.get_ticks() - RoundStart) / 1000)) + " seconds", (SCREENSIZE[0] / 2, SCREENSIZE[1] / 2 + 30), 30)  # web: show this run's time
        DisplayText("Press any key to play again", (SCREENSIZE[0] / 2, SCREENSIZE[1] / 2 + 85), 24)  # web: offer replay
        pygame.display.flip()
        Waiting = True
        while Waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:  # web: stop from the end screen too
                    # Once we have exited the main program loop we can stop the game engine:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:  # web: restart at level 1
                    Waiting = False
            CLOCK.tick(30)
            await asyncio.sleep(0)  # web: keep the end screen responsive

        RoundStart = pygame.time.get_ticks()  # web: restart the timer after the replay key


asyncio.run(main())  # web: start the coroutine
