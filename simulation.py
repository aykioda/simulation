'''
make a simulation of habitat
'''
import random, math, pygame

scale = 30
smoothness = 20
screenx, screeny = 4,4
# eventTrigger_ms = 1000 # maybe can remove / depend on allele
screen = pygame.display.set_mode((screenx*scale, screeny*scale))
clock = pygame.time.Clock()
running = True
population = []
calcDistPair = lambda distance, angle, rounding=0: (round(distance * math.cos(angle * 3.14 / 180),rounding), round(distance * math.sin(angle * 3.14 / 180),rounding))
#---
temp_hungry = 2
ticks = 3
biddles=[1,1]
blueberries=[screenx,screenx*screeny]

class biddle:
    #! if reach box when energy >= 0 then can drink
    #! change random.randint(1,2) to relate to energy
    _range = [10,10,9]
    _baseMin = [3, 3, 1]
    variatedStat = lambda index: biddle._baseMin[index] + random.randint(0, biddle._range[index])
    calcGradient = lambda allele, index: round(255 / (biddle._range[index] + biddle._baseMin[index]) * allele)
    foodRadius = [(x,y) for x in range(-1,2) for y in range(-1,2)]
    def __init__(self) -> None:
        self.range = biddle.variatedStat(0)
        self.energy = biddle.variatedStat(1)
        self.speed = (biddle.variatedStat(2)) / 10 # squares/ms
        self.startStat = (self.range, self.energy, self.speed)
        self.hungry = False
        self.colour = (biddle.calcGradient(self.range,0), biddle.calcGradient(self.energy,1), biddle.calcGradient(self.speed,2))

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
            changeInX, changeInY = calcDistPair(moveDistance, moveAngle)
            predictedx, predictedy = round(changeInX+self.x), round(changeInY+self.y)
            if 0 <= predictedx < screenx-1 and 0 <= predictedy < screeny-1 and not (changeInX + changeInY == 0): break
        self.interacting = math.ceil(moveDistance/self.speed)
        self.queued_movingx, self.queued_movingy = calcDistPair(moveDistance/self.interacting, moveAngle, rounding=4)

    def living(self):
        if self.energy<=0: return 'dead'
        if self.cooldown:
            self.x, self.y = round(self.x + self.queued_movingx,4), round(self.y + self.queued_movingy,4)
            self.interacting -= 1
            self.energy -= 1
            if self.interacting <= 0: 
                self.x, self.y = round(self.x), round(self.y)
                for surrounding in biddle.foodRadius:
                    lookingAt = (self.x+surrounding[0], self.y+surrounding[1])
                    if lookingAt in blueberry.exist.keys():
                        self.energy = self.startStat[1]
                        del blueberry.exist[lookingAt]
                        break
                self.cooldown = False
        if random.randint(1,temp_hungry) == 1:
            self.hungry = True
        if self.hungry and not self.cooldown:
            self.cooldown = True
            self.math_randomMovement()
            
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

def main():
    global population, running
    pygame.init()
    for suitableEnvironment in range(random.randint(blueberries[0],blueberries[1])):
        blueberry()
    for size in range(random.randint(biddles[0],biddles[1])):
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
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()