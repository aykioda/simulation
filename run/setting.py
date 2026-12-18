import pygame
pygame.init()
themes ={'colour': {'grass': [(52, 167, 4)],
                    'blueberry': [(38, 134, 224), (39, 62, 106), (84, 104, 159)]
                    },
        'monochrome': {"grass": [(204, 204, 204)],
                       "blueberry":[(97, 97, 97),(94, 94, 94), (90, 90, 90)],
                       "sprite":[(50,50,50), (55,55,55), (60,60,60), (65,65,65)]
                       }
        }

SCALE = 100
SCREENX, SCREENY = 6,6
THEME = 'monochrome'
blueberries =[15,15]
biddlesPopulation = [4,4]
TICKS = 500
CLOCK = pygame.time.Clock()
SCREEN = pygame.display.set_mode((SCREENX*SCALE, SCREENY*SCALE))