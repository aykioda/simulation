# simulation of a habitat
when play button is pressed, shows a (tiny) ecosystem.
variables in settings can be changed to simulate different sized environments with different starting variables
food web: biddle -> blueberry

## play it in your browser
https://aykioda.github.io/simulation/web/

it can take a few seconds to load the first time (it downloads python into the browser).

## run it on your computer
1. download or clone this repo
2. create a virtual environment with Python 3.14 or earlier
3. install dependencies with `python -m pip install -r requirements.txt`
4. go into the `run` folder and run `python main.py`

starting values (map size, scale, theme, number of biddles and blueberries) can be changed in `run/setting.py`

## build the web version
1. `python -m pip install pygbag`
2. from the top folder, run `python -m pygbag --build run`
3. copy `run/build/web` into `docs/web`
## plans
- effects
- settings in playtime
- data collection
    - super().collectData(self, tick) -> tick = deathTick - birthTick
    - print(obj.df.sort_values(by=['survival time']))
