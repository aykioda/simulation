from random import randint; from setting import *; from speciesTemplate import plant

class blueberry(plant):
    allPopulation = pygame.sprite.Group()
    populationCoord = []
    def __init__(self, customCoord:tuple=()) -> None:
        birthCell = super().calcStat(self)[0] if not customCoord else customCoord
        super().__init__(birthCell)
        blueberry.populationCoord.append(birthCell)

    def update(self):
        if randint(1,400) == 1:
            babyCoord = self.reproduce(self.__class__)
            if babyCoord: blueberry.allPopulation.add(blueberry(customCoord=babyCoord))