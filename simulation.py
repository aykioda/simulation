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
        blueberry.allPopulation.add(blueberry())
    for _ in range(randint(biddlesPopulation[0],biddlesPopulation[1])):
        biddle.allPopulation.add(biddle())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        biddle.allPopulation.update()
        blueberry.allPopulation.update()

        SCREEN.fill(themes[THEME]['grass'][0])
        biddle.allPopulation.draw(SCREEN)
        blueberry.allPopulation.draw(SCREEN)

        pygame.display.flip()
        CLOCK.tick(TICKS)

    pygame.quit()

if __name__ == "__main__":
    main()