import pygame, asyncio
from random import randint
from effects import *; from setting import *; from plants import *; from animals import *

def drawGrid():
    for x in range(0, SCREENX*SCALE, SCALE):
        for y in range(0, SCREENY*SCALE, SCALE):
            border = pygame.Rect(x, y, SCALE, SCALE)
            pygame.draw.rect(SCREEN, (0,0,0), border, 1)

async def main():
    running = True
    for _ in range(randint(blueberries[0],blueberries[1])):
        blueberry.allPopulation.add(blueberry())
    for _ in range(randint(biddlesPopulation[0],biddlesPopulation[1])):
        biddle.allPopulation.add(biddle())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        toDraw = [blueberry, biddle]
        for creature in toDraw: creature.allPopulation.update()
        SCREEN.fill(themes[THEME]['grass'][0])
        for creature in toDraw: creature.allPopulation.draw(SCREEN)
        if len(biddlesPopulation) == 0: running = False

        pygame.display.flip()
        CLOCK.tick(TICKS)
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())