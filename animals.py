from setting import *; from plants import *; from effects import *; from speciesTemplate import animal
import pandas, pygame, math, random

#- animation: calc where obj goes in frame
def math_randomMovement(self):
    calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
    while True:
        moveAngle, moveDistance = random.randint(1,360), random.randint(1,self.range)
        changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
        predictedx, predictedy = round(changeInX+self.rect.x), round(changeInY+self.rect.y)
        if 0 <= predictedx < SCREENX*SCALE and 0 <= predictedy < SCREENY*SCALE and not (changeInX == 0 and changeInY == 0): break
    self._moveFrames = math.ceil(moveDistance/(self.speed/5))
    return calcDistPair((self.speed/5), moveAngle, rounding=4)

#-----
class biddle(animal):
    populationCoord = [] #- only for calcStat()
    df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self) -> None: #! custom
        coord, self.startStat, self.colour = super().calcStat(self,[10,10,9],[5,5,1])
        super().__init__(self.colour,coord)
        self.range, self.energy, self.speed = self.startStat

    def _checkHunger(self):
        if not hasattr(self,'_moveFrames') or self.energy <= self.startStat[1]*3/4: #- find food
            self._qx, self._qy = math_randomMovement(self)
        elif self._moveFrames > 0: #- moving
            self._moveFrames -= 1
            self.energy -= self.startStat[1]//20
            self.rect.x = round(self.rect.x + self._qx)
            self.rect.y = round(self.rect.y + self._qy)
        elif self._moveFrames == 0: #- arrived
            if super().isThereFood(blueberry): self.energy = self.startStat[1]
            self._moveFrames -= 1
        if random.randint(1,4) == 1: #- energy loss
            self.energy -= 1

    #- main 
    def update(self):
        if self.energy <= 0:
            self.kill()
        self._checkHunger()
