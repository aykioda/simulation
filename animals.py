from setting import *; from plants import *; from effects import *; from speciesTemplate import animal
import pandas, pygame, math

#- animation: calc where obj goes in frame
def math_randomMovement(self):
    calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
    while True:
        moveAngle, moveDistance = random.randint(1,360), random.randint(1,self.range)
        changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
        predictedx, predictedy = round(changeInX+self.parent.x), round(changeInY+self.parent.y)
        if 0 <= predictedx < screenx and 0 <= predictedy < screeny and not (changeInX + changeInY == 0): break
    self.parent._interacting = math.ceil(moveDistance/(self.speed/10*3/2))
    return calcDistPair(moveDistance/self.parent._interacting, moveAngle, rounding=4)

#-----
class biddle(animal):
    populationCoord = [] #- only for calcStat()
    df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self, customStat:list=[], customCoords:tuple=()) -> None:
        coord, self.startStat, self.colour = super().calcStat(self,[10,10,9],[5,5,1])
        super().__init__(self.colour,coord)
        self.range, self.energy, self.speed = self.startStat
        
        self._interacting = 0
        self._cooldown = False
        self.canReproduce = not self._cooldown and self._interacting <= 0

    #- prolly not optimised but don't touch
    def _movingAnimation(self):
        self._interacting -= 1
        self.energy -= self.startStat[1]//20
        if self._interacting <= 0: 
            self.rect.x = round(self.rect.x + self._qx)
            self.rect.y = round(self.rect.y + self._qy)
            self._cooldown = False
            self._interacting = 3
        else:
            self.rect.x = round(self.rect.x + self._qx)
            self.rect.y = round(self.rect.y + self._qy)

    #- moving/can eat/will move/lose energy
    def _checkHunger(self):
        if self._cooldown: self._movingAnimation()
        elif self._interacting == 3:
            resultingEnergy = super().isThereFood(blueberry)
            if resultingEnergy: self.energy = self.startStat[1]
            self._interacting -= 1
        elif self._interacting > 0:
            self._interacting -= 1
        elif self.energy <= self.startStat[1]*3/4:
            self._cooldown = True
            self._qx, self._qy = math_randomMovement(self)
        if random.randint(1,4) == 1:
            self.energy -= 1

    #- main 
    def update(self, tick):
        if self.energy <= 0:
            super().collectData(self, tick)
            self.kill()
        self._checkHunger()
        # if self.canReproduce and self.aliveTime > 2000: self.canReproduce = super().reproduce()
