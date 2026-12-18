import random
import pygame.sprite
from setting import *; from effects import *

#- init: calc variation for one obj
def variatedStat(*diffnmin) -> tuple[list[int], list[int]]:
    variation = []
    colour = []
    for stat in diffnmin:
        variated = stat[1] + random.randint(0,stat[0])
        colourIntensity = round(255 / (stat[0] + stat[1]) * variated)
        variation.append(variated)
        colour.append(colourIntensity)
    return variation, colour

def getNearbyFreeCell(self,nearby):
    takenCoord = [sprite.currentCell() for sprite in nearby]
    rangeCoord = [(self.currentCell()[0] + dx, self.currentCell()[1] + dy) for dx in range(-1, 2) for dy in range(-1, 2)]
    freeCoord = [coord for coord in rangeCoord
                 if coord not in takenCoord and 0 <= coord[0] < SCREENX and 0 <= coord[1] < SCREENY]
    return freeCoord

def checkInArea(anyone=False, surroundedRange=None):
    def decorator(func):
        def wrapper(self, species, *args, **kwargs):
            if anyone:
                obj = pygame.sprite.spritecollideany(self, species.allPopulation,
                    collided=lambda sprite, other: other is not sprite and getattr(sprite, 'hitbox', sprite.rect).colliderect(other.rect)
                )
                result = func(self, obj, *args, **kwargs)
            elif surroundedRange:
                obj = pygame.sprite.spritecollide(self,species.allPopulation,False)
                # + 1 as obj found includes itself
                if surroundedRange[0]+1 <= len(obj) <= surroundedRange[1]+1:
                    result = func(self, obj, *args, **kwargs)
                else: result = None
            else: result = None
            return result
        return wrapper
    return decorator

class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.born = pygame.time.get_ticks()

    def __str__(self) -> str:
        return self.__class__.__name__

    @staticmethod
    def spriteShape(obj, shape, size=1,customCoord=[]):
        coord = customCoord if customCoord else obj.birthCell
        padding = SCALE // 3 if shape == 'circle' and hasattr(obj, '_lean') else 0
        obj.image = pygame.Surface((size * SCALE + padding * 2, size * SCALE + padding * 2), pygame.SRCALPHA)
        rshape = obj.image.get_rect()
        match shape:
            case 'rect':
                pygame.draw.rect(obj.image, obj.colour, rshape)
            case 'circle':
                center = tuple(c + l for c, l in zip(rshape.center,obj._lean))
                pygame.draw.circle(obj.image, obj.colour, center, SCALE // 3)
        return obj.image.get_rect(topleft=(coord[0] * SCALE - padding, coord[1] * SCALE - padding))

    #- init: set all variated for one obj
    @staticmethod
    def calcStat(obj, variety:list[int] = [], baseMin:list[int] = []): #! add custom stat
        while True:
            coord=(random.randint(0, SCREENX-1), random.randint(0, SCREENY-1))
            if coord not in obj.__class__.populationCoord: break
        if variety and baseMin:
            startStat, colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
            if THEME == 'monochrome': colour = random.choice(themes[THEME]['sprite'])
            return coord, startStat, colour
        else:
            return coord, [], []

class animal(Sprite):
    def __init__(self, colour, birthCell):
        super().__init__()
        self.colour = colour
        self.birthCell = birthCell
        self.rect = super().spriteShape(self, 'rect')
        self.pos = pygame.Vector2(self.rect.topleft)
        self.hitbox = self.rect.inflate(2 * SCALE, 2 * SCALE)
        self.extraFood = 1

    def currentCell(self):
        return round(self.rect.topleft[0]/SCALE), round(self.rect.topleft[1]/SCALE)

    @checkInArea(anyone=True)
    def isThereFood(self, foodObj):
        if foodObj:
            foodObj.__class__.populationCoord.remove(foodObj.birthCell)
            foodObj.kill()
            return True
        return None

    @checkInArea(anyone=True)
    def reproduce(self, partner):
        if partner and partner.extraFood > 0:
            partner.extraFood -= 1
            self.extraFood -= 1
            if random.randint(1,2) == 1:
                canPlace = getNearbyFreeCell(self, self.allPopulation)
                if canPlace:
                    print(f'{str(self)}: reproduce')
                    return random.choice(canPlace)
        return None

    """@staticmethod
    def collectData(obj, tick):
        species = obj.__class__
        species.df.loc[len(species.df)] = [obj.startStat[0], obj.startStat[1], obj.startStat[2], tick/1000]"""

class plant(Sprite):
    def __init__(self, birthCell:tuple[int,int]) -> None:
        super().__init__()
        self.colour = random.choice(themes[THEME]['blueberry'])
        self.birthCell = birthCell
        self._lean = random.randint(-SCALE//3,SCALE//3), random.randint(-SCALE//3,SCALE//3)
        self.rect = super().spriteShape(self, 'circle')

    def currentCell(self):
        # plant doesn't move, so can return self.birthCell
        return self.birthCell

    @checkInArea(surroundedRange=[2,4])
    def reproduce(self,nearby):
        canPlace = getNearbyFreeCell(self, nearby)
        print(f'{str(self)}: reproduce')
        if canPlace: return random.choice(canPlace)
        return None