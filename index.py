import random
import turtle
from constants_module import *
from classes_module import *

screen = turtle.Screen()
screen.setup(SCREEN['width'], SCREEN['height'], 0, 0)
screen.bgcolor(SCREEN['bgColor'])

largest_radius = SNOWFLAKE_SIZE_RANGE[1] / 2
left = -SCREEN['width'] / 2 + largest_radius
right = SCREEN['width'] / 2 - largest_radius
bottom = -SCREEN['height'] / 2 + SNOWFLAKE_BOTTOM_MARGIN + largest_radius
top = SCREEN['height'] / 2 - largest_radius

snowflakes = []
for _ in range(SNOWFLAKE_COUNT):
    size = random.randint(*SNOWFLAKE_SIZE_RANGE)
    pos = (random.randint(int(left), int(right)), random.randint(int(bottom), int(top)))
    snowflake = Snowflake(size, pos)
    snowflake.render()
    snowflakes.append(snowflake)

turtle.done()
