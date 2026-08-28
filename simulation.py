import pygame
from random import randint
from effects import *; from setting import *; from plants import *; from animals import *

def drawGrid():
    for x in range(0, SCREENX*SCALE, SCALE):
        for y in range(0, SCREENY*SCALE, SCALE):
            border = pygame.Rect(x, y, SCALE, SCALE)
            pygame.draw.rect(SCREEN, (0,0,0), border, 1)

def main():
    running = True
    pygame.init()
    for _ in range(randint(blueberries[0],blueberries[1])):
        totalBlueberry.add(blueberry())
    for _ in range(randint(biddlesPopulation[0],biddlesPopulation[1])):
        totalBiddle.add(biddle())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        totalBiddle.update()
        totalBlueberry.update()

        SCREEN.fill(colour['grass'])
        totalBiddle.draw(SCREEN)
        totalBlueberry.draw(SCREEN)

        pygame.display.flip()
        CLOCK.tick(TICKS)

    pygame.quit()

if __name__ == "__main__":
    main()