import random
from setting import *; from effects import *

def variatedStat(*diffnmin):
    variation = []
    colour = []
    for stat in diffnmin:
        variated = stat[1] + random.randint(0,stat[0])
        colourIntensity = round(255 / (stat[0] + stat[1]) * variated)
        variation.append(variated)
        colour.append(colourIntensity)
    return variation, colour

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

class animal:
    foodRadius = [(x,y) for x in range(-1,2) for y in range(-1,2)]
    reproduceRadius = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    random.shuffle(foodRadius)
    def __init__(self,varietyNbaseMin:list=[], customCoord:tuple=()) -> None:
        self.x, self.y = self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1)) if not customCoord else customCoord
        variety, baseMin = varietyNbaseMin
        self.startStat, self.colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
        self.interacting = 0
        self.cooldown = False
        self.canReproduce = not self.cooldown and self.interacting <= 0
        self.dead = False
        
        
    @checkInArea(foodRadius)
    def isThereFood(self, foodObj):
        if isinstance(foodObj, list): foodObj = foodObj[0]
        if foodObj and delete(foodObj.__class__, foodObj, deleting=True):
            #? print(f'food coord: {foodObj.coord}')
            return self.startStat[1]

    @checkInArea(reproduceRadius)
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
        return True

    def noDirectlyNext(self, typeOfSpecies):
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            if typeOfSpecies.populationCoord.get((self.x + dx, self.y + dy)):
                return False
        return True

    @staticmethod
    def birth(typeOfSpecies, obj):
        typeOfSpecies.population.append(obj)
        typeOfSpecies.populationCoord.setdefault(obj.parent.coord, []).append(obj)
        return pygame.time.get_ticks()
    
    @staticmethod
    def death(obj, tick):
        species = obj.__class__
        species.df.loc[len(species.df)] = [obj.parent.startStat[0], obj.parent.startStat[1], obj.parent.startStat[2], tick/1000]
        delete(species, obj, deleting = True)

class plant:
    reproduceRadius = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    def __init__(self, customCoord:tuple=()) -> None:
        self.x, self.y = self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1)) if not customCoord else customCoord
        self.canReproduce = 20
        self.shade = random.choice([colour[key] for key in colour if 'blueberry' in key])
        self.lean = random.randint(scale//3*1,scale//3*2), random.randint(scale//3*1,scale//3*2)
    
    @checkInArea(reproduceRadius)
    def reproduce(self, surrounding, coord):
        if surrounding and len(surrounding) < 3: 
            typeOfSpecies = surrounding[0].__class__
            while True:
                newCoords = tuple(map(lambda x, offset: x+offset, coord, random.choice(self.reproduceRadius)))
                if 0 <= newCoords[0] < screenx and 0 <= newCoords[1] < screeny: break
            print(typeOfSpecies)
            typeOfSpecies(customCoords=newCoords)
            #particleList['birth'].drawSelf(screen,newCoords,scale) #! need this to last longer

    @staticmethod
    def birth(typeOfSpecies, obj):
        typeOfSpecies.population.append(obj)
        typeOfSpecies.populationCoord.setdefault(obj.parent.coord, []).append(obj)
        return pygame.time.get_ticks()