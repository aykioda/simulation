import random, pygame
from effects import *; from setting import *; from plants import *; from animals import *

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

def updatePopulation(species):
    curPopulation = tuple(species.population)
    survivors = [creature for creature in curPopulation if creature.living(tick=pygame.time.get_ticks()) != 'dead']
    newborns = [creature for creature in species.population if creature not in curPopulation]
    species.population = survivors + newborns
    return True if species.population else False

def main():
    running = True
    pygame.init()
    for _ in range(random.randint(blueberries[0],blueberries[1])):
        blueberry()
    for _ in range(random.randint(biddlesPopulation[0],biddlesPopulation[1])):
        biddle()

    while running:
        screen.fill(colour['grass'])
        for berries in blueberry.population: berries.drawSelf()
        for biddles in biddle.population: biddles.drawSelf()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        running = updatePopulation(biddle), updatePopulation(blueberry)

        pygame.display.flip()
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()
    #print(biddle.df.sort_values(by=['survival time']))