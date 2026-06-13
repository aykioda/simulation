import pygame
from effects import *
colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

scale = 20
screenx, screeny = 50,50
blueberries =[screenx*screeny//2,screenx*screeny//3*2]
biddlesPopulation = [screenx*screeny//8,screenx*screeny//6]
ticks = 9
clock = pygame.time.Clock()
screen = pygame.display.set_mode((screenx*scale, screeny*scale))

def delete(objectClass, item, deleting = False):
    if isinstance(item, list): item = item[0]
    try: coordPopulation = objectClass.populationCoord[item.coord]
    except: return False
    if item in coordPopulation:
        coordPopulation.remove(item)
    if deleting and item in objectClass.population:
        objectClass.population.remove(item)
    if not coordPopulation:
        objectClass.populationCoord.pop(item.coord, None)
    return True