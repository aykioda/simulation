'''
make a simulation of habitat
'''
import random, math, pygame, pandas

colour = {'grass': (52, 167, 4),
          'blueberry1': (38, 134, 224),
          'blueberry2': (39, 62, 106),
          'blueberry3': (84, 104, 159)}

scale = 10
screenx, screeny = 80,80
curTick = 0
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
clock = pygame.time.Clock()
running = True
calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
#---
temp_hungry = 2 #! change random.randint(1,2) to relate to energy
ticks = 60
biddles=[screenx*screeny//2,screenx*screeny//2]
blueberries=[screenx*screeny//2,screenx*screeny//2]

def variatedStat(diff, minimum):
    variated = minimum + random.randint(0,diff)
    colourIntensity = round(255 / (diff + minimum) * variated)
    return variated, colourIntensity

class animal:
    foodRadius = [(x,y) for x in range(-1,2) for y in range(-1,2)] #! change so depend on range stat
    random.shuffle(foodRadius)
    population = []
    def __init__(self,variety,baseMin) -> None:
        self.colour = [0,0,0]
        self.range, self.colour[0] = variatedStat(variety[0], baseMin[0])
        self.energy, self.colour[1] = variatedStat(variety[1], baseMin[1])
        self.speed, self.colour[2] = variatedStat(variety[2], baseMin[2])
        self.speed = self.speed / 10 # squares/ms
        self.startStat = (self.range, self.energy, self.speed)

        self.x,self.y = random.randint(0, screenx-1), random.randint(0,screeny-1)
        self.interacting = 0
        self.cooldown = False

    def math_randomMovement(self):
        while True:
            moveAngle, moveDistance = random.randint(1,360), random.randint(1,min(self.range, screenx, screeny))
            changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
            predictedx, predictedy = round(changeInX+self.x), round(changeInY+self.y)
            if 0 <= predictedx < screenx-1 and 0 <= predictedy < screeny-1 and not (changeInX + changeInY == 0): break
        self.interacting = math.ceil(moveDistance/(self.speed*3/2))
        self.queued_x, self.queued_y = calcDistPair(moveDistance/self.interacting, moveAngle, rounding=4)

    def drawSelf(self):
        pygame.draw.rect(screen, self.colour , pygame.Rect(self.x*scale, self.y*scale, scale, scale))
    
class biddle(animal):
    df = pandas.DataFrame(columns=['range', 'energy', 'speed', 'survival time'])
    def __init__(self) -> None:
        super().__init__(variety = [10,10,9], baseMin = [5, 5, 1])
    
    def __str__(self) -> str:
        return '({} range, {} energy, {} speed)'.format(self.startStat[0], self.startStat[1], self.startStat[2])
    def __del__(self):
        biddle.df.loc[len(biddle.df)] = [self.startStat[0], self.startStat[1], self.startStat[2], curTick/1000]

    def isThereBlueberry(self):
        for surrounding in biddle.foodRadius:
            lookingAt = (self.x+surrounding[0], self.y+surrounding[1])
            if lookingAt in blueberry.population.keys():
                self.energy = self.startStat[1]
                del blueberry.population[lookingAt]
                break

    def moving(self):
        self.interacting -= 1
        self.energy -= round(self.energy/20, 3)
        if self.interacting <= 0: 
            self.x, self.y = round(self.x + self.queued_x), round(self.y + self.queued_y)
            self.isThereBlueberry()
            self.cooldown = False
        else:
            self.x, self.y = round(self.x + self.queued_x,4), round(self.y + self.queued_y,4)

    def living(self):
        if self.energy <= 0: return 'dead'
        if self.cooldown: self.moving()
        elif self.energy <= self.startStat[1]*3/4:
            self.cooldown = True
            self.math_randomMovement()
        if random.randint(1,temp_hungry) == 1:
            self.energy -= 1

class blueberry:
    population = {}
    def __init__(self) -> None:
        self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1))
        blueberry.population[self.coord] = self
        self.shade = random.choice([colour[key] for key in colour if 'blueberry' in key])
    
    def drawSelf(self):
        pygame.draw.circle(screen, self.shade, (self.coord[0]*scale, self.coord[1]*scale), scale/2)

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

def envSpecies():
    for biddles in biddle.population: biddles.drawSelf()
    for berries in blueberry.population: blueberry.population[berries].drawSelf()

def main():
    global running
    pygame.init()
    for suitableEnvironment in range(random.randint(blueberries[0],blueberries[1])):
        blueberry()
    for size in range(random.randint(biddles[0],biddles[1])):
        biddle.population.append(jogdle := biddle())

    while running:
        global curTick
        curTick = pygame.time.get_ticks()
        screen.fill(colour['grass'])
        envSpecies()
        #drawGrid()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        for creature in biddle.population:
            if creature.living() == 'dead':
                biddle.population.remove(creature)
                del creature
                if len(biddle.population) == 0: running = False

        pygame.display.flip()
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()
    biddle.df['score'] = biddle.df.sum(axis=1)
    print(biddle.df)