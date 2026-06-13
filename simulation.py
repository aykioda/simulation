import random, pygame
from effects import *
from setting import *
from plants import *
from animals import *

particleList = {'birth': particle('circle', (255, 246, 185), 0.3)}
biddlesPopulation = [screenx*screeny//8,screenx*screeny//6]
blueberries =[screenx*screeny//2,screenx*screeny//3*2]
extra = []
curTick = 0

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

def main():
    global running
    pygame.init()
    for _ in range(random.randint(blueberries[0],blueberries[1])):
        blueberry()
    for _ in range(random.randint(biddlesPopulation[0],biddlesPopulation[1])):
        biddle()

    while running:
        global curTick
        curTick = pygame.time.get_ticks()
        screen.fill(colour['grass'])
        for berries in blueberry.population: berries.drawSelf()
        for biddles in biddle.population: biddles.drawSelf()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        curPopulation = tuple(biddle.population)
        survivors = [creature for creature in curPopulation if creature.living(tick=curTick) != 'dead']
        newborns = [creature for creature in biddle.population if creature not in curPopulation]
        biddle.population = survivors + newborns
        if not biddle.population: running = False

        pygame.display.flip()
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()
    #print(biddle.df.sort_values(by=['survival time']))