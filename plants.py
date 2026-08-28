from setting import *; from speciesTemplate import plant

class blueberry(plant):
    populationCoord = []
    def __init__(self, customCoords:tuple=()) -> None:
        coord = super().calcStat(self)[0] if not customCoords else customCoords
        super().__init__(coord)