import pygame
colour = {'grass': [(52, 167, 4)],
          'blueberry': [(38, 134, 224), (39, 62, 106), (84, 104, 159)]}

SCALE = 150
SCREENX, SCREENY = 5,5
blueberries =[10,10]
biddlesPopulation = [2,2]
TICKS = 210
CLOCK = pygame.time.Clock()
SCREEN = pygame.display.set_mode((SCREENX*SCALE, SCREENY*SCALE))