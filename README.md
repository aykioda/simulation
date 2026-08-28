# simulation of a habitat
food web: biddle -> blueberry

## to fix
- redo anything related to populationCoord (replaced with pygame.sprite.Group())
    - isThereFood()
- check .reproduce()
- plant breeding

## plans
- particles
- .reproduce():
    - self.canReproduce = not self._cooldown and self._moveFrames <= 0
    - if self.canReproduce and self.aliveTime > 2000: self.canReproduce = super().reproduce()
- data collection
    - super().collectData(self, tick)
    - print(obj.df.sort_values(by=['survival time']))
