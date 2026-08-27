from setting import *; from speciesTemplate import plant
import random

class blueberry(plant):
    populationCoord = []
    def __init__(self, customCoords:tuple=()) -> None:
        coord = super().calcStat(self)[0] if not customCoords else customCoords
        super().__init__(coord)

    #- main
    def update(self, tick): #! crashes
        self.aliveTime = pygame.time.get_ticks() - self.born
        if self.aliveTime > 2000 and len(totalBlueberry) < 80 and random.randint(1,10) == 1:
            super().reproduce(self.__class__)