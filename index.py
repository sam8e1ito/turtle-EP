import turtle
from constants_module import *
from classes_module import *

t = turtle.Turtle()
t.showturtle()

screen = turtle.Screen()
screen.setup(SCREEN['width'], SCREEN['height'], 0, 0)
screen.bgcolor(SCREEN['bgColor'])

snowflake1 = Snowflake(30, (200,300))
snowflake1.render()

turtle.done()