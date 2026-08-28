from setting import *; from effects import *
import pygame, random
totalMiniBiddle = pygame.sprite.Group()

class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.born = pygame.time.get_ticks()

    @staticmethod
    def spriteShape(obj, shape, size=1):
        obj.image = pygame.Surface((size * SCALE, size * SCALE), pygame.SRCALPHA)
        rshape = obj.image.get_rect()
        match shape:
            case 'rect':    pygame.draw.rect(obj.image, obj.colour, rshape)
            case 'circle':  pygame.draw.circle(obj.image, obj.colour, rshape.center, SCALE // 3)
        return obj.image.get_rect(topleft=(obj.coord[0] * SCALE, obj.coord[1] * SCALE))

    #- init: set all variated for one obj
    @staticmethod
    def calcStat(obj):
        while True:
            coord=(random.randint(0, SCREENX-1), random.randint(0, SCREENY-1))
            if coord not in obj.__class__.populationCoord: break
        startStat, colour = (7,7,2), (0,0,0)
        return coord, startStat, colour

class animal(Sprite):
    def __init__(self, colour, coord):
        super().__init__()
        self.colour = colour
        self.coord = coord
        self.rect = super().spriteShape(self, 'circle')

class miniBiddle(animal):
    populationCoord = [] #- only for calcStat()
    def __init__(self) -> None:
        coord, self.startStat, self.colour = super().calcStat(self)
        super().__init__(self.colour, coord)

def main():
    running = True
    pygame.init()
    totalMiniBiddle.add(miniBiddle())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False

        totalMiniBiddle.update()

        SCREEN.fill(colour['grass'])
        totalMiniBiddle.draw(SCREEN)

        pygame.display.flip()
        CLOCK.tick(TICKS)

    pygame.quit()

if __name__ == "__main__":
    main()