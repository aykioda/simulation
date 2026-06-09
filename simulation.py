'''
make a simulation of habitat
'''
import random, math, pygame

scale = 30
smoothness = 20
screenx, screeny = 10,10
# eventTrigger_ms = 1000 # maybe can remove / depend on allele
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
clock = pygame.time.Clock()
running = True
population = []

class biddle:
    _range = 5
    _base = [10, 10]
    variation = lambda diff: random.randint(-diff, diff)
    calcGradient = lambda alleleStr: 255/(biddle._range * 2) * (alleleStr + biddle._range)
    def __init__(self) -> None:
        rangeAlleleStr = biddle.variation(biddle._range)
        energyAlleleStr = biddle.variation(biddle._range)
        self.range = biddle._base[0]  + rangeAlleleStr
        self.energy = biddle._base[1] + energyAlleleStr
        self.maxStat = (self.range, self.energy)
        self.hungry = False
        self.colour = (biddle.calcGradient(energyAlleleStr), biddle.calcGradient(rangeAlleleStr), 0)

        self.x,self.y = random.randint(0, screenx-1), random.randint(0,screeny-1)
        self.interacting = 0
        self.cooldown = False
    
    def __str__(self) -> str:
        return '({} range, {} energy)'.format(self.range, self.energy)
    def __del__(self):
        pass
        # return alive time

    def math_randomMovement(self):
        while True:
            moveAngle, moveDistance = random.randint(1,360), random.randint(1,min(self.range, screenx, screeny))
            changeInX, changeInY = round(moveDistance * math.cos(moveAngle * 3.14 / 180)), round(moveDistance * math.sin(moveAngle * 3.14 / 180))
            predictedx, predictedy = round(changeInX+self.x), round(changeInY+self.y)
            if 0 <= predictedx < screenx-1 and 0 <= predictedy < screeny-1 and not (changeInX + changeInY == 0): break
        return changeInX, changeInY, moveDistance
    
    def living(self):
        if self.energy<=0: return 'dead'
        if self.cooldown and not self.interacting: 
            self.cooldown = False
        if self.interacting:
            #! if in self.range have blueberry and self.hungry is true, go to blueberry and delete blueberry
            self.x, self.y = round(self.x + self.queued_movingx/smoothness,4), round(self.y + self.queued_movingy/smoothness,4)
            self.interacting -= 1
            if self.interacting == 0: 
                self.cooldown = True
                self.x, self.y = round(self.x), round(self.y)
        if random.randint(1,2) == 1: #! will change condition to relate to energy
            self.hungry = True
        if self.hungry and not self.interacting and not self.cooldown:
            #! if reach box when energy >= 0 then can drink
            self.interacting = smoothness
            self.queued_movingx, self.queued_movingy, loseEnergy = self.math_randomMovement()
            self.energy -= loseEnergy
        # print((self.x, self.y), list(blueberry.exist.keys()))
        if (self.x, self.y) in blueberry.exist.keys():
            self.energy = self.maxStat[1]
            del blueberry.exist[(self.x,self.y)]
            
        pygame.draw.rect(screen, self.colour , pygame.Rect(self.x*scale, self.y*scale, scale, scale))

class blueberry:
    exist = {}
    def __init__(self) -> None:
        coord = (random.randint(0, screenx-1), random.randint(0, screeny-1))
        self.body = pygame.Rect(coord[0]*scale, coord[1]*scale, scale, scale)
        blueberry.exist[coord] = self

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

def envSpecies():
    for berry in blueberry.exist: pygame.draw.rect(screen, (0,255,255), blueberry.exist[berry].body)

def main(biddles=[20,40], blueberries=[10,30]):
    global population, running
    pygame.init()
    for suitableEnvironment in range(random.randint(biddles[0],biddles[1])):
        blueberry()
    for size in range(random.randint(blueberries[0],blueberries[1])):
        population.append(jogdle := biddle())

    while running:
        screen.fill((74,50,128))
        drawGrid()
        envSpecies()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        for creature in population:
            if creature.living() == 'dead':
                population.remove(creature)
                del creature
                if len(population) == 0: running = False

        pygame.display.flip()
        clock.tick(10)

    pygame.quit()

if __name__ == "__main__":
    main()