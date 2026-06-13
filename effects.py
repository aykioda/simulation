from setting import *
import pygame

class particle():
    def __init__(self, *properties) -> None:
        self.shape, self.colour, self.radius = properties
    
    def drawSelf(self, screen, coord:tuple, scale:int):
        match self.shape:
            case 'circle': return pygame.draw.circle(screen, self.colour, coord*scale, self.radius*scale)

particleList = {'birth': particle('circle', (255, 246, 185), 0.3)}