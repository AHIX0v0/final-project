import pygame
import random
import math
import sys

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cut The Fish!")

clock = pygame.time.Clock()


font = pygame.font.SysFont("simhei", 30)
big_font = pygame.font.SysFont("simhei", 55)


BG = (10, 45, 75)
WHITE = (255, 255, 255)
RED = (255, 60, 60)


score = 0
lives = 5
game_over = False


fishes = []
particles = []
trail = []

FISH_TYPES = [
    ("🐟", (80, 180, 255)),
    ("🐠", (255, 150, 40)),
    ("🐡", (255, 220, 60)),
    ("🦈", (150, 170, 190)),
    ("🐬", (100, 220, 230)),
    ("🐙", (200, 80, 220))
]