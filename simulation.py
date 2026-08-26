import pygame
from random import randint
from effects import *; from setting import *; from plants import *; from animals import *

def drawGrid():
    for x in range(0, screenx*scale, scale):
        for y in range(0, screeny*scale, scale):
            border = pygame.Rect(x, y, scale, scale)
            pygame.draw.rect(screen, (0,0,0), border, 1)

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

        screen.fill(colour['grass'])
        totalBiddle.draw(screen)
        totalBlueberry.draw(screen)

        pygame.display.flip()
        clock.tick(ticks)

    pygame.quit()

if __name__ == "__main__":
    main()
    #print(biddle.df.sort_values(by=['survival time']))