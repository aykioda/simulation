import pygame
from effects import *
colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

SCALE = 30
SCREENX, SCREENY = 5,5
blueberries =[4,4]
biddlesPopulation = [1,1]
TICKS = 5
CLOCK = pygame.time.Clock()
SCREEN = pygame.display.set_mode((SCREENX*SCALE, SCREENY*SCALE))
totalBiddle = pygame.sprite.Group()
totalBlueberry = pygame.sprite.Group()