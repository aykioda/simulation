'''
make a simulation of habitat
'''
import random, math, pandas, pygame

colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

scale = 30
screenx, screeny = 20,20
curTick = 0
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
clock = pygame.time.Clock()
running = True
#---
temp_hungry = 2 #! change random.randint(1,2) to relate to energy
ticks = 7
biddles= [screenx*screeny//8,screenx*screeny//8]
blueberries=[screenx*screeny//2,screenx*screeny//2]

def variatedStat(*diffnmin):
    variation = []
    colour = []
    for stat in diffnmin:
        variated = stat[1] + random.randint(0,stat[0])
        colourIntensity = round(255 / (stat[0] + stat[1]) * variated)
        variation.append(variated)
        colour.append(colourIntensity)
    return variation, colour

def delete(objectClass, item, deleting = False):
    if not (isinstance(item,biddle) or isinstance(item,blueberry)): item = item[0]
    if deleting: objectClass.population.remove(item)
    try: coordPopulation = objectClass.populationCoord[item.coord]
    except: return False
    if coordPopulation not in objectClass.population:
        objectClass.populationCoord.pop(item.coord, None)
        return True

class animal:
    def __init__(self,variety:list,baseMin:list) -> None:
        self.x, self.y = self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1))
        self.startStat, self.colour = variatedStat((variety[0], baseMin[0]), (variety[1], baseMin[1]), (variety[2], baseMin[2]))
        self.range, self.energy, self.speed = self.startStat
        self.foodRadius = [(x,y) for x in range(-1,2) for y in range(-1,2)]
        random.shuffle(self.foodRadius)

    def isThereFood(self, coord, target):
        for dx,dy in self.foodRadius:
            lookingAt = (coord[0]+dx, coord[1]+dy)
            foodObj = target.populationCoord.get(lookingAt)
            if foodObj:
                if delete(blueberry,foodObj, deleting=True):
                    return self.startStat[1]
                else:
                    print('um')


class biddle:
    population = []
    populationCoord = {}
    df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self) -> None:
        self.parent = animal(variety = [10,10,9], baseMin = [5, 5, 1])
        self.range, self.energy, self.speed = self.parent.startStat
        self.x,self.y = self.coord = self.parent.x, self.parent.y
        biddle.population.append(self)
        biddle.populationCoord.setdefault(self.coord, []).append(self)
        self.interacting = 0
        self.cooldown = False
        self.eating = 0

    def drawSelf(self): pygame.draw.rect(screen, self.parent.colour, pygame.Rect(self.x*scale, (self.y-1)*scale, scale, scale))

    def math_randomMovement(self):
        calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
        while True:
            moveAngle, moveDistance = random.randint(1,360), random.randint(1,min(self.range, screenx*scale-self.x, screeny*scale-self.y))
            changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
            predictedx, predictedy = round(changeInX+self.x), round(changeInY+self.y)
            if 1 <= predictedx < screenx and 1 <= predictedy < screeny and not (changeInX + changeInY == 0): break
        self.interacting = math.ceil(moveDistance/(self.speed/10*3/2))
        return calcDistPair(moveDistance/self.interacting, moveAngle, rounding=4)

    def move(self, posX, posY):
        delete(biddle, self)
        self.x, self.y = self.coord = (posX, posY)
        biddle.populationCoord.setdefault(self.coord, []).append(self)

    def living(self):
        if self.energy <= 0:
            biddle.df.loc[len(biddle.df)] = [self.parent.startStat[0], self.parent.startStat[1], self.parent.startStat[2], curTick/1000]
            delete(biddle, self, deleting = True)
            return 'dead'
        if self.cooldown: self.moving()
        elif self.eating == 3:
            resultingEnergy = self.parent.isThereFood(self.coord, blueberry)
            if resultingEnergy: self.energy = resultingEnergy
            self.eating -= 1
        elif self.eating > 0:
            self.eating -= 1
        elif self.energy <= self.parent.startStat[1]*3/4:
            self.cooldown = True
            self._qx, self._qy = self.math_randomMovement()
        if random.randint(1,temp_hungry) == 1:
            self.energy -= 1

    def moving(self):
        self.interacting -= 1
        self.energy -= round(self.energy/20, 3)
        if self.interacting <= 0: 
            self.move(round(self.x + self._qx), round(self.y + self._qy))
            self.cooldown = False
            self.eating = 3
        else:
            self.move((self.x + self._qx), (self.y + self._qy))

class blueberry:
    population = []
    populationCoord = {}
    def __init__(self) -> None:
        while True:
            self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1))
            if self.coord not in self.populationCoord.keys(): break
        blueberry.population.append(self)
        blueberry.populationCoord.setdefault(self.coord, []).append(self)
        self.shade = random.choice([colour[key] for key in colour if 'blueberry' in key])
        self.lean = random.randint(scale//3*1,scale//3*2), random.randint(scale//3*1,scale//3*2)
    
    def drawSelf(self): pygame.draw.circle(screen, self.shade, (self.coord[0]*scale+self.lean[0], self.coord[1]*scale-self.lean[1]), scale/3)

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

def envSpecies():
    for berries in blueberry.population: berries.drawSelf()
    for biddles in biddle.population: biddles.drawSelf()

def main():
    global running
    pygame.init()
    for suitableEnvironment in range(random.randint(blueberries[0],blueberries[1])):
        blueberry()
    for size in range(random.randint(biddles[0],biddles[1])):
        biddle()

    while running:
        global curTick
        curTick = pygame.time.get_ticks()
        screen.fill(colour['grass'])
        envSpecies()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        survivors = []
        for creature in tuple(biddle.population):
            if creature.living() != 'dead':
                survivors.append(creature)
        biddle.population = survivors
        if not biddle.population:
            running = False

        pygame.display.flip()
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()
    biddle.df['score'] = biddle.df.sum(axis=1)
    print(biddle.df)