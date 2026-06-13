from setting import *; from speciesTemplate import plant
import random

class blueberry:
    population = []
    populationCoord = {}
    def __init__(self, customCoords:tuple=()) -> None:
        while True:
            self.parent = plant(customCoord=customCoords)
            if self.parent.coord not in self.populationCoord.keys(): break
        self.coord = self.parent.coord
        self.born = self.parent.birth(blueberry,self)
    
    def drawSelf(self): pygame.draw.circle(screen, self.parent.shade, (self.coord[0]*scale+self.parent.lean[0], self.coord[1]*scale+self.parent.lean[1]), scale/3)

    def living(self, tick): #! crashes
        self.aliveTime = pygame.time.get_ticks() - self.born
        if self.aliveTime > 2000 and len(blueberry.population) < 80: # and random.randint(1,100):
            self.parent.reproduce(self.__class__,self.coord)