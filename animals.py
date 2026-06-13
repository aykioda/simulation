from setting import *; from plants import *; from effects import *
import pandas, pygame, math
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
        variety, baseMin = varietyNbaseMin
        self.x, self.y = self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1)) if not customCoord else customCoord
        self.startStat, self.colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
        self.interacting = 0
        self.cooldown = False
        self.canReproduce = not self.cooldown and self.interacting <= 0
        self.death = False
        
    @checkInArea(foodRadius)
    def isThereFood(self, foodObj):
        if isinstance(foodObj, list): foodObj = foodObj[0]
        if foodObj and delete(blueberry, foodObj, deleting=True): #! change to not just blueberry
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
            biddle(customStat=newStat, customCoords=newCoords)
            particleList['birth'].drawSelf(screen,newCoords,scale) #! need this to last longer
            partner.parent.canReproduce = False
            return False
        return True

    def noDirectlyNext(self, typeOfSpecies):
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            if typeOfSpecies.populationCoord.get((self.x + dx, self.y + dy)):
                return False
        return True

class biddle:
    population = []
    populationCoord = {}
    df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self, customStat:list=[], customCoords:tuple=()) -> None:
        statCalc = [[10,10,9],[5, 5, 1]]
        if customStat: statCalc = customStat if isinstance(customStat[0], list) else [customStat, [1,1,1]]
        while True:
            self.parent = animal(varietyNbaseMin=statCalc, customCoord=customCoords)
            if self.parent.coord not in biddle.populationCoord: break
        self.range, self.energy, self.speed = self.startStat = self.parent.startStat 
        biddle.population.append(self)
        biddle.populationCoord.setdefault(self.parent.coord, []).append(self)
        self.interacting = self.parent.interacting
        self.cooldown = self.parent.cooldown
        self.born = pygame.time.get_ticks()
        self.aliveTime = 0

    def drawSelf(self): pygame.draw.rect(screen, self.parent.colour, pygame.Rect(round(self.parent.x)*scale, round(self.parent.y)*scale, scale, scale))
    
    def math_randomMovement(self):
        calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
        while True:
            moveAngle, moveDistance = random.randint(1,360), random.randint(1,self.range)
            changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
            predictedx, predictedy = round(changeInX+self.parent.x), round(changeInY+self.parent.y)
            if 0 <= predictedx < screenx and 0 <= predictedy < screeny and not (changeInX + changeInY == 0): break
        self.interacting = math.ceil(moveDistance/(self.speed/10*3/2))
        return calcDistPair(moveDistance/self.interacting, moveAngle, rounding=4)

    def die(self,tick):
        recordData(self.__class__,self,tick)
        delete(biddle, self, deleting = True)

    def move(self, posX, posY):
        oldCoord = self.parent.coord
        newCoord = (max(0, min(screenx-1, round(posX))), max(0, min(screeny-1, round(posY))))
        if oldCoord in biddle.populationCoord:
            coordPopulation = biddle.populationCoord[oldCoord]
            if self in coordPopulation:
                coordPopulation.remove(self)
            if not coordPopulation:
                biddle.populationCoord.pop(oldCoord, None)
        self.parent.x, self.parent.y = self.parent.coord = newCoord
        biddle.populationCoord.setdefault(newCoord, []).append(self)

    def checkHunger(self):
        if self.cooldown: self.movingAnimation()
        elif self.interacting == 3:
            #? print(f'{self.parent.coord}: {self.energy} -> {self.parent.death}')
            resultingEnergy = self.parent.isThereFood(blueberry)
            if resultingEnergy: self.energy = resultingEnergy
            self.interacting -= 1
        elif self.interacting > 0:
            self.interacting -= 1
        elif self.energy <= self.parent.startStat[1]*3/4:
            self.cooldown = True
            self._qx, self._qy = self.math_randomMovement()
        if random.randint(1,4) == 1:
            self.energy -= 1

    def living(self,tick):
        self.aliveTime = pygame.time.get_ticks() - self.born
        self.coord = self.parent.coord
        if self.parent.death:
            self.die(tick)
            return 'dead'
        if self.energy <= 0: 
            self.parent.death = True
            self.parent.colour = [0,0,0]
        self.checkHunger()
        if self.parent.canReproduce and self.aliveTime > 2000:
            self.parent.canReproduce = self.parent.reproduce(self.__class__, self.__class__)

    def movingAnimation(self):
        self.interacting -= 1
        self.energy -= self.startStat[1]//20
        if self.interacting <= 0: 
            self.move(round(self.parent.x + self._qx), round(self.parent.y + self._qy))
            self.cooldown = False
            self.interacting = 3
        else:
            self.move((self.parent.x + self._qx), (self.parent.y + self._qy))
