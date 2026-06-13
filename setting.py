import pygame
colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

scale = 20
screenx, screeny = 50,50
ticks = 9
clock = pygame.time.Clock()
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
running = True

def recordData(species, obj, tick):
    species.df.loc[len(species.df)] = [obj.parent.startStat[0], obj.parent.startStat[1], obj.parent.startStat[2], tick/1000]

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