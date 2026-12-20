import asyncio
from random import choice
from animals import *

running = True
paused = False

def drawGrid():
    for x in range(0, settings['screen_x'].currentVal * settings['scale'].currentVal, settings['scale'].currentVal):
        for y in range(0, settings['screen_y'].currentVal * settings['scale'].currentVal, settings['scale'].currentVal):
            border = pygame.Rect(x, y, settings['scale'].currentVal, settings['scale'].currentVal)
            pygame.draw.rect(dSetting.SCREEN, (0,0,0), border, 1)

def drawSettings():
    box = pygame.Rect(settings['screen_x'].currentVal * settings['scale'].currentVal - PANEL_WIDTH, 0, PANEL_WIDTH, settings['screen_y'].currentVal * settings['scale'].currentVal)
    pygame.draw.rect(surface=dSetting.SCREEN, color=(255, 255, 255), rect=box)

def simulation(allCreature):
    global running, paused
    redraw = []
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.MOUSEBUTTONDOWN and paused:
            for checkClick in dSetting.allSettings:
                returned = checkClick.click(event.pos)
                if returned: redraw.append(returned)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: return True, not paused
    if 'scale' in redraw:
        for obj in allCreature:
            for creature in obj.allPopulation: creature.rescaling()
        dSetting.currentScale = settings['scale'].currentVal
    if not paused:
        for obj in allCreature: obj.allPopulation.update()
    if any(changed in ['scale', 'screen_x', 'screen_y'] for changed in redraw):
        dSetting.SCREEN = pygame.display.set_mode((settings['screen_x'].currentVal * settings['scale'].currentVal, settings['screen_y'].currentVal * settings['scale'].currentVal))
    dSetting.SCREEN.fill(choice(themes[settings['theme'].currentVal]['grass']))
    for obj in allCreature: obj.allPopulation.draw(dSetting.SCREEN)
    if paused:
        drawSettings()
        for option in dSetting.allSettings: option.draw()

    if not paused:
        if len(biddle.allPopulation) == 0: return False, True
        else: return True, False
    else: return True, True


async def main():
    global running, paused
    envRunning = False
    allSprite = [blueberry, biddle]

    while running:
        if envRunning:
            envRunning, paused = simulation(allSprite)
        else:
            blueberry.allPopulation.empty()
            blueberry.populationCoord=[]
            biddle.allPopulation.empty()
            biddle.populationCoord=[]
            for _ in range(settings["blueberry"].currentVal): blueberry.allPopulation.add(blueberry())
            for _ in range(settings["biddle"].currentVal): biddle.allPopulation.add(biddle())
            envRunning = True
        pygame.display.flip()
        CLOCK.tick(120)
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())