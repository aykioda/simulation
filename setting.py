import pygame
from effects import *
colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

scale = 200
screenx, screeny = 5,5
blueberries =[4,4]
biddlesPopulation = [1,1]
ticks = 5
clock = pygame.time.Clock()
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
totalBiddle = pygame.sprite.Group()
totalBlueberry = pygame.sprite.Group()

def delete(objectClass, item, deleting = False):
    if isinstance(item, list): item = item[0]
    try: coordPopulation = objectClass.populationCoord[item.coord]
    except: return False
    if item in coordPopulation: coordPopulation.remove(item)
    if deleting and item in objectClass.population:
        print(objectClass.population, end=' -> ')
        objectClass.population.remove(item)
        print(objectClass.population)
    if not coordPopulation: objectClass.populationCoord.pop(item.coord, None)
    return True