import pygame
pygame.init()
themes ={'colour': {'grass': [(52, 167, 4)],
                    'blueberry': [(38, 134, 224), (39, 62, 106), (84, 104, 159)]},
        'mono': {"grass": [(204, 204, 204)],
                "blueberry":[(97, 97, 97),(94, 94, 94), (90, 90, 90)],
                "sprite":[(50,50,50), (55,55,55), (60,60,60), (65,65,65)]}
        }
PANEL_WIDTH = 250
CLOCK = pygame.time.Clock()

defaultSettings = {
    'scale': 50,
    'screen_x': 20,
    'screen_y': 20,
    'theme': 'colour',
    'blueberry': 175,
    'biddle': 75
}

class dSetting:
    fontsize = 20
    textFont = pygame.font.Font(None, fontsize)
    allSettings = []
    posFromLeft = defaultSettings['screen_x'] * defaultSettings['scale'] - PANEL_WIDTH + 5
    currentScale = defaultSettings['scale']
    SCREEN = pygame.display.set_mode((
                defaultSettings['screen_x'] * defaultSettings['scale'],
                defaultSettings['screen_y'] * defaultSettings['scale']))

    def __init__(self, name, optionDetail):
        self.name = name
        self.currentVal = defaultSettings[name]
        self.buttonType = optionDetail[0]
        self.range = optionDetail[1]

        self.allSettings.append(self)
        self.posFromTop = (len(self.allSettings) + 1) * (self.fontsize + 3)
        self.buttons = []

    def drawButton(self, displacement, displayText:str, pos, width, height, action):
        box = pygame.Rect(self.posFromLeft + displacement, self.posFromTop, width, height)
        pygame.draw.rect(surface=dSetting.SCREEN, color=(100, 100, 100), rect=box)
        text = self.textFont.render(displayText, True, (255, 255, 255))
        if isinstance(pos,str): pos = text.get_rect(center=box.center)
        dSetting.SCREEN.blit(text, pos)
        self.buttons.append((box, action))

    def drawText(self, displayText, pos:tuple[int], colour:tuple[int] = (0,0,0)):
        text = self.textFont.render(displayText, True, colour)
        dSetting.SCREEN.blit(text, pos)

    def draw(self):
        self.buttons = []
        self.drawText(self.name, (self.posFromLeft, self.posFromTop))
        match self.buttonType:
            case "range":
                self.drawButton(80,"-","center",20,20, 'subtract')
                self.drawText(str(self.currentVal),(self.posFromLeft+110, self.posFromTop))
                self.drawButton(160,"+","center",20,20, 'add')
            case "choice":
                for amount, choice in enumerate(self.range):
                    self.drawButton(80 + 70* amount,choice,"center",60,20, choice)

    def click(self, mousePos):
        changed = None
        for rect, action in self.buttons:
            if rect.collidepoint(mousePos):
                if action == "subtract" and self.range[0] < self.currentVal:
                    self.currentVal-=1
                elif action ==  "add" and self.currentVal < self.range[1]:
                    self.currentVal+=1
                elif self.buttonType == "choice":
                    self.currentVal = action
                dSetting.posFromLeft = settings['screen_x'].currentVal * settings['scale'].currentVal - PANEL_WIDTH + 5
                if self.name in ['blueberry', 'biddle']:
                    self.range = [1, settings['screen_x'].currentVal * settings['screen_y'].currentVal // 2]
                changed = self.name
        return changed

settings = {
    'scale': dSetting('scale', ["range", [20, 1000]]),
    'screen_x': dSetting('screen_x', ["range", [3, 100]]),
    'screen_y': dSetting('screen_y', ["range", [3, 100]]),
    'theme': dSetting('theme', ["choice", ["colour", "mono"]]),
    'blueberry': dSetting('blueberry', ["range", [1, defaultSettings['screen_x'] * defaultSettings['screen_y'] // 2]]),
    'biddle': dSetting('biddle', ["range", [1, defaultSettings['screen_x'] * defaultSettings['screen_y'] // 2]])
}

blueberryReproduceChance = 800