# simulation of a habitat
food web: biddle -> blueberry

## to fix
- replace checkInArea() to pygame.sprite collide (mask?) -> fix .isThereFood()

## plans
- .reproduce():
    - apply .isThereFood() logic
    - self.canReproduce = not self._cooldown and self._moveFrames <= 0
    - if self.canReproduce and self.aliveTime > 2000: self.canReproduce = super().reproduce()
- particles
- data collection
    - super().collectData(self, tick) -> tick = deathTick - birthTick
    - print(obj.df.sort_values(by=['survival time']))
