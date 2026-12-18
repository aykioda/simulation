# simulation of a habitat
when play button is pressed, shows a (tiny) ecosystem.
variables in settings can be changed to simulate different sized environments with different starting variables
food web: biddle -> blueberry

## How to run it
1. download all the files in this github page
2. create a virtual environment with a supported Python version (Python 3.14 or earlier)
3. install dependencies with `python -m pip install -r requirements.txt`
4. run `python simulation.py`

## plans
- effects
- settings in playtime
- data collection
    - super().collectData(self, tick) -> tick = deathTick - birthTick
    - print(obj.df.sort_values(by=['survival time']))
