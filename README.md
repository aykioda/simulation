# simulation of a habitat
when play button is pressed, shows a (tiny) ecosystem.
variables in settings can be changed to simulate different sized environments with different starting variables
food web: biddle -> blueberry

## How to run it
1. download all the files in this github page
2. download pygame (pandas to collect data of biddle survival statistics)
3. run main.py

## plans
- effects
- settings in playtime
- data collection
    - super().collectData(self, tick) -> tick = deathTick - birthTick
    - print(obj.df.sort_values(by=['survival time']))
