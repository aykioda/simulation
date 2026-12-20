from plants import *; from effects import *; from speciesTemplate import animal
import pygame, math, random

#- animation: calc where obj goes in frame
def math_randomMovement(self):
    calcDistPair = lambda distance, angle: (distance * math.cos(angle * 3.14 / 180), distance * math.sin(angle * 3.14 / 180))
    while True:
        moveAngle, moveDistance = random.randint(1,360), random.randint(1,self.range)*settings['scale'].currentVal
        changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
        predictedX, predictedY = changeInX+self.rect.x, changeInY+self.rect.y
        if 0 <= predictedX < (settings['screen_x'].currentVal - 1) * settings[
            'scale'].currentVal and 0 <= predictedY < (settings['screen_y'].currentVal - 1) * settings[
            'scale'].currentVal and not (changeInX == 0 and changeInY == 0):
            break
    self._moveFrames = moveDistance//(self.speed/5)
    return calcDistPair(moveDistance/self._moveFrames, moveAngle)

def changePosition(self, change:list, reduceEnergy=False):
    if reduceEnergy: self.energy -= math.hypot(change[0], change[1]) / settings['scale'].currentVal
    self.pos += (change[0], change[1])
    self.rect.topleft = round(self.pos.x), round(self.pos.y)

#-----
class biddle(animal):
    allPopulation = pygame.sprite.Group()
    populationCoord = [] #- only for calcStat()
    # df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self, customCoord=None) -> None: #! custom
        generatedCoord, self.startStat, self.colour = super().calcStat(self,[10,10,9],[5,5,1])
        if customCoord is None: birthCell = generatedCoord
        else: birthCell = customCoord
        super().__init__(self.colour,birthCell)
        biddle.populationCoord.append(birthCell)
        self.range, self.energy, self.speed = self.startStat

    def _checkHunger(self):
        if not hasattr(self,'_moveFrames') or (self._moveFrames <= -1 and self.energy <= self.startStat[1]*4/5): #- find food
            self._qx, self._qy = math_randomMovement(self)  # type: ignore[bad-argument-type]
        elif self._moveFrames > 0: #- moving
            self._moveFrames -= 1
            if randint(1,2) == 1: self.energy -=0.05
            changePosition(self, [self._qx, self._qy])
        elif self._moveFrames == 0: #- arrived
            self.hitbox = self.rect.inflate(2*settings['scale'].currentVal,2*settings['scale'].currentVal)
            food = super().isThereFood(blueberry)
            if food and self.energy >= self.startStat[1]*3/5: self.extraFood += 1
            elif food: self.energy = self.startStat[1]
            self._moveFrames -= 1
        elif self._moveFrames == -1 and random.randint(1,2) == 1 and self.extraFood > 0:
            self.energy -= 1
            avgCoord = super().reproduce(biddle)
            if avgCoord: biddle.allPopulation.add(biddle(customCoord=avgCoord))
        if self._moveFrames < 0 and random.randint(1,2) == 1: #- energy loss
            self.energy -= 2

    #- main 
    def update(self):
        if self.energy <= 0:
            biddle.populationCoord.remove(self.birthCell)
            self.kill()
            return
        self._checkHunger()
