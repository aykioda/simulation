import setting
from random import randint; from speciesTemplate import plant

class blueberry(plant):
    allPopulation = setting.pygame.sprite.Group()
    populationCoord = []
    def __init__(self, customCoord:tuple=()) -> None:
        birthCell = super().calcStat(self)[0] if not customCoord else customCoord
        super().__init__(birthCell)
        blueberry.populationCoord.append(birthCell)

    def update(self):
        if randint(1,setting.blueberryReproduceChance) == 1:
            babyCoord = self.reproduce(self.__class__)
            if babyCoord: blueberry.allPopulation.add(blueberry(customCoord=babyCoord))