from setting import *; from plants import *; from effects import *; from speciesTemplate import animal
import pandas, pygame, math

def math_randomMovement(self):
    calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
    while True:
        moveAngle, moveDistance = random.randint(1,360), random.randint(1,self.range)
        changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
        predictedx, predictedy = round(changeInX+self.parent.x), round(changeInY+self.parent.y)
        if 0 <= predictedx < screenx and 0 <= predictedy < screeny and not (changeInX + changeInY == 0): break
    self.parent.interacting = math.ceil(moveDistance/(self.speed/10*3/2))
    return calcDistPair(moveDistance/self.parent.interacting, moveAngle, rounding=4)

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
        self.born = self.parent.birth(biddle, self)

    def drawSelf(self): pygame.draw.rect(screen, self.parent.colour, pygame.Rect(round(self.parent.x)*scale, round(self.parent.y)*scale, scale, scale))

    def movingAnimation(self):
        self.parent.interacting -= 1
        self.energy -= self.startStat[1]//20
        if self.parent.interacting <= 0: 
            self.move(round(self.parent.x + self._qx), round(self.parent.y + self._qy))
            self.parent.cooldown = False
            self.parent.interacting = 3
        else:
            self.move((self.parent.x + self._qx), (self.parent.y + self._qy))

    def move(self, posX, posY):
        oldCoord = self.parent.coord
        newCoord = (max(0, min(screenx-1, round(posX))), max(0, min(screeny-1, round(posY))))
        if oldCoord in biddle.populationCoord:
            coordPopulation = biddle.populationCoord[oldCoord]
            if self in coordPopulation: coordPopulation.remove(self)
            if not coordPopulation: biddle.populationCoord.pop(oldCoord, None)
        self.parent.x, self.parent.y = self.parent.coord = newCoord
        biddle.populationCoord.setdefault(newCoord, []).append(self)

    def checkHunger(self):
        if self.parent.cooldown: self.movingAnimation()
        elif self.parent.interacting == 3:
            #? print(f'{self.parent.coord}: {self.energy} -> {self.parent.dead}')
            resultingEnergy = self.parent.isThereFood(blueberry)
            if resultingEnergy: self.energy = resultingEnergy
            self.parent.interacting -= 1
        elif self.parent.interacting > 0:
            self.parent.interacting -= 1
        elif self.energy <= self.parent.startStat[1]*3/4:
            self.parent.cooldown = True
            self._qx, self._qy = math_randomMovement(self)
        if random.randint(1,4) == 1:
            self.energy -= 1

    def living(self, tick):
        self.aliveTime = pygame.time.get_ticks() - self.born
        self.coord = self.parent.coord
        if self.parent.dead:
            self.parent.death(self, tick)
            return 'dead'
        if self.energy <= 0: 
            self.parent.dead = True
            self.parent.colour = [0,0,0]
        self.checkHunger()
        if self.parent.canReproduce and self.aliveTime > 2000:
            self.parent.canReproduce = self.parent.reproduce(self.__class__, self.__class__)
