"""Draw head.png, the snake's head, for Snakey Maze.

The original head.png from December 2019 did not survive, so this redraws one
(2026). The game rotates the image itself, so the head faces up, the
direction the snake starts moving in. Run it from anywhere:

    python make_head.py
"""
import os

import pygame

SIZE = 30
HERE = os.path.dirname(os.path.abspath(__file__))

GREEN = (70, 180, 80)       # DARKGREEN in the game
LIGHT = (120, 220, 110)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
TONGUE = (230, 40, 60)


def draw_head():
    head = pygame.Surface((SIZE, SIZE), pygame.SRCALPHA)
    # Forked tongue poking out of the top
    pygame.draw.line(head, TONGUE, (15, 7), (15, 2), 2)
    pygame.draw.line(head, TONGUE, (15, 2), (12, 0), 2)
    pygame.draw.line(head, TONGUE, (15, 2), (18, 0), 2)
    # Head: a rounded body that narrows towards the snout
    pygame.draw.ellipse(head, GREEN, (3, 5, 24, 25))
    pygame.draw.ellipse(head, LIGHT, (9, 14, 12, 10))
    # Eyes
    for x in (9, 21):
        pygame.draw.circle(head, WHITE, (x, 12), 4)
        pygame.draw.circle(head, BLACK, (x, 11), 2)
    return head


if __name__ == "__main__":
    pygame.init()
    pygame.image.save(draw_head(), os.path.join(HERE, "head.png"))
    print("Saved head.png")
