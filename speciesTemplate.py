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

#! replace w pygame collide
def checkInArea(area):
    def decorator(func):
        def wrapper(self, species, *args, **kwargs):
            for dx, dy in area:
                lookingAt = (self.x+dx, self.y+dy)
                obj = species.populationCoord.get(lookingAt)
                result = func(self, obj, *args, **kwargs)
                if result is not None:
                    return result
        return wrapper
    return decorator

class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.born = pygame.time.get_ticks()

    @staticmethod
    def spriteShape(obj, shape, size=1):
        obj.image = pygame.Surface([screenx, screeny])
        obj.image.fill(colour['grass'])
        match shape:
            case 'rect':    pygame.draw.rect(obj.image, obj.colour, pygame.Rect(obj.coord[0]*scale, obj.coord[1]*scale, size*scale, size*scale))
            case 'circle':  pygame.draw.circle(obj.image, obj.colour, (obj.coord[0]*scale+obj._lean[0], obj.coord[1]*scale+obj._lean[1]), scale/3)
        return obj.image.get_rect()

    #- init: set all variated for one obj
    @staticmethod
    def calcStat(obj, variety:list[int] = [], baseMin:list[int] = [], custom = []): #! add custom stat
        while True:
            coord=(random.randint(0, screenx-1), random.randint(0, screeny-1))
            if coord not in obj.__class__.populationCoord: break
        if not variety and baseMin:
            return coord, [], []
        else:
            startStat, colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
            return coord, startStat, colour

class animal(Sprite):
    foodRadius = [(x,y) for x in range(-1,2) for y in range(-1,2)]
    reproduceRadius = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    random.shuffle(foodRadius)

    def __init__(self, colour, coord):
        super().__init__()
        self.colour = colour
        self.coord = coord
        self.rect = super().spriteShape(self, 'rect')
        
    @checkInArea(foodRadius)
    def isThereFood(self, foodObj):
        if isinstance(foodObj, list): foodObj = foodObj[0]
        if foodObj and delete(foodObj.__class__, foodObj, deleting=True):
            #? print(f'food coord: {foodObj.coord}')
            pass

    """@checkInArea(reproduceRadius)
    def reproduce(self, partner, typeOfSpecies):
        if isinstance(partner, list): partner = partner[0]
        if partner and partner.aliveTime > 2000 and partner.parent.canReproduce and self.noDirectlyNext(typeOfSpecies): # and random.randint(1,20) == 1:
            newStat = list(map(lambda vals: sum(vals)//2, zip(self.startStat, partner.startStat)))
            while True:
                newCoords = tuple(map(lambda x, offset: x+offset,(partner.parent.x, partner.parent.y), random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])))
                if 0 <= newCoords[0] < screenx and 0 <= newCoords[1] < screeny: break
            typeOfSpecies(customStat=newStat, customCoords=newCoords)
            particleList['birth'].drawSelf(screen,newCoords,scale) #! need this to last longer
            partner.parent.canReproduce = False
            return False
        return True"""
    
    @staticmethod
    def collectData(obj, tick):
        species = obj.__class__
        species.df.loc[len(species.df)] = [obj.startStat[0], obj.startStat[1], obj.startStat[2], tick/1000]

class plant(Sprite):
    reproduceRadius = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    def __init__(self, coord:tuple[int,int]) -> None:
        super().__init__()
        self.canReproduce = 20
        self.coord = coord
        self.colour = random.choice([colour[key] for key in colour if 'blueberry' in key])
        self._lean = random.randint(scale//3*1,scale//3*2), random.randint(scale//3*1,scale//3*2)
        self.shape = super().spriteShape(self, 'circle')
    
    @checkInArea(reproduceRadius)
    def reproduce(self, surrounding): #! broken
        pass