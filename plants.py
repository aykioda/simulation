from setting import *
import random
class blueberry:
    population = []
    populationCoord = {}
    def __init__(self) -> None:
        while True:
            self.coord = (random.randint(0, screenx-1), random.randint(0, screeny-1))
            if self.coord not in self.populationCoord.keys(): break
        blueberry.population.append(self)
        blueberry.populationCoord.setdefault(self.coord, []).append(self)
        self.shade = random.choice([colour[key] for key in colour if 'blueberry' in key])
        self.lean = random.randint(scale//3*1,scale//3*2), random.randint(scale//3*1,scale//3*2)
    
    def drawSelf(self): pygame.draw.circle(screen, self.shade, (self.coord[0]*scale+self.lean[0], self.coord[1]*scale+self.lean[1]), scale/3)
