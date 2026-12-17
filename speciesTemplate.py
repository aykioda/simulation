import random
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

def checkInArea(func):
    def wrapper(self, species, *args, **kwargs):
        obj = pygame.sprite.spritecollideany(
            self,
            species.allPopulation,
            collided=lambda sprite, other: other is not sprite and getattr(sprite, 'hitbox', sprite.rect).colliderect(other.rect)
        )
        result = func(self, obj, *args, **kwargs)
        if result is not None:
            return result
    return wrapper

class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.born = pygame.time.get_ticks()

    @staticmethod
    def spriteShape(obj, shape, size=1,customCoord=[]):
        coord = customCoord if customCoord else obj.coord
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
    def calcStat(obj, variety:list[int] = [], baseMin:list[int] = [], custom = []): #! add custom stat
        while True:
            coord=(random.randint(0, SCREENX-1), random.randint(0, SCREENY-1))
            if coord not in obj.__class__.populationCoord: break
        if variety and baseMin:
            startStat, colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
            return coord, startStat, colour
        else:
            return coord, [], []

class animal(Sprite):
    def __init__(self, colour, coord):
        super().__init__()
        self.colour = colour
        self.coord = coord
        self.rect = super().spriteShape(self, 'rect')
        self.pos = pygame.Vector2(self.rect.topleft)
        self.hitbox = self.rect.inflate(2 * SCALE, 2 * SCALE)
        self.extraFood = 1
        
    @checkInArea
    def isThereFood(self, foodObj):
        if foodObj:
            foodObj.__class__.populationCoord.remove(foodObj.coord)
            foodObj.kill()
            return True

    @checkInArea
    def reproduce(self, partner):
        if partner and partner.extraFood > 0:
            self.extraFood -= 1
            partner.extraFood -= 1
            if random.randint(1,2) == 1:
                print('reproduce')
                babyCoord = round(partner.rect.x / SCALE), round(partner.rect.y / SCALE) #! random surrounding?
                return babyCoord
    
    """@staticmethod
    def collectData(obj, tick):
        species = obj.__class__
        species.df.loc[len(species.df)] = [obj.startStat[0], obj.startStat[1], obj.startStat[2], tick/1000]"""

class plant(Sprite):
    def __init__(self, coord:tuple[int,int]) -> None:
        super().__init__()
        self.colour = random.choice(colour['blueberry'])
        self.coord = coord
        self._lean = random.randint(-SCALE//3,SCALE//3), random.randint(-SCALE//3,SCALE//3)
        self.rect = super().spriteShape(self, 'circle')