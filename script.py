import turtle
import math
import random
from config import *
from formen import *
from Baum_neu import *

######WENN MAN SCREEN.TRACER(0) MACHT WIRD ES DIREKT GEZEICHNET
screen = turtle.Screen()
screen.tracer(0)
screen.title("Weihnachtskarte")
screen.bgcolor("#b81414")
screen.setup(width=1500, height=780, startx=0, starty=0)

hintergrund = turtle.Turtle()
hintergrund.speed(0)
hintergrund.hideturtle()

vordergrund = turtle.Turtle()
vordergrund.speed(0)
vordergrund.hideturtle()

# Kreis für Die Mitte
hintergrund.penup()
hintergrund.goto(0, 150)
hintergrund.setheading(180)
hintergrund.pendown()
hintergrund.pencolor("White")
# Kreis füllen farbe
hintergrund.fillcolor("White")
hintergrund.begin_fill()
hintergrund.circle(300)
hintergrund.end_fill()


# Waldbooden
hintergrund.penup()
hintergrund.goto(-750, -390)
hintergrund.setheading(0)
hintergrund.pendown()
hintergrund.color(Waldbooden)
hintergrund.begin_fill()
for _ in range(2):
    hintergrund.forward(1500)
    hintergrund.left(90)
    hintergrund.forward(40)
    hintergrund.left(90)
hintergrund.end_fill()

# Baum Hintergrund 1
for i in range(6):
    posx_Baum = -750 + 250 * i
    posx_Baum_klein = -600 + 250 * i
    #Baum_zeichnen(hintergrund, (posx_Baum, -350), Baum_hintergrund, 150)
    #Baum_zeichnen(hintergrund, (posx_Baum_klein, -350), Baum_hintergrund, 90)
    Baum_neu_zeichnen(hintergrund, (posx_Baum, -220), Baum_hintergrund, 400)
    Baum_neu_zeichnen(hintergrund, (posx_Baum_klein, -260), Baum_hintergrund, 240)

# Extra Bäume
Baum_neu_zeichnen(hintergrund, (-820, -190), Baum_hintergrund, 746)
Baum_neu_zeichnen(hintergrund, (-430, -220), Baum_hintergrund, 580)
Baum_neu_zeichnen(hintergrund, (400, -220), Baum_hintergrund, 603)
Baum_neu_zeichnen(hintergrund, (650, -190), Baum_hintergrund, 720)
#
# Baum_Hintergrund_2
for j in range(6):
    posx_Baum_klein_mittel = -680 + 250 * j
    Baum_neu_zeichnen(hintergrund, (posx_Baum_klein_mittel, -280), Baum_hintergrund_2, 260)
# Baum Hintergrund 3 ( Mittelgrund )
for j in range(5):
    posx_Baum_mittelgrund = -550 + 250 * j
    Baum_neu_zeichnen(hintergrund, (posx_Baum_mittelgrund, -260), Baum_mittelgrund, 390)

zeit = 0


def animiere():
    global zeit
    vordergrund.clear()
    vordergrund.pensize(2)

    # Baum Fordergrund Links
    for i in range(4):
        posx_Baum_fordergrund = -670 + 130 * i
        groese_absteigend = 520 - 50 * i
        wind = math.sin(zeit + i * 0.6) * 5
        Baum_neu_zeichnen(vordergrund, (posx_Baum_fordergrund, -210 + i*0.1*-210), Baum_fordergrund, groese_absteigend, "#1E4D45", wind)

    # Baum Fordergrund Rechts
    for i in range(4):
        groese_aufsteigend = 520 - 50 * i
        posx_Baum_fordergrund = 670 - 130 * i
        wind = math.cos(zeit + i * 0.6) * 5
        Baum_neu_zeichnen(vordergrund, (posx_Baum_fordergrund, -210 + i*0.1*-210), Baum_fordergrund, groese_aufsteigend, "#1E4D45", wind)

    screen.update()
    zeit += 0.1
    screen.ontimer(animiere, 20)

# Reentieere und Weihnachtsmann
#hintergrund.penup()
#hintergrund.goto(-60, 0)
#hintergrund.setheading(-45)
#hintergrund.pendown()
#hintergrund.color(Reentier)
#
#hintergrund.begin_fill()
#for _ in range(2):
#    hintergrund.circle(25, 90)
#    hintergrund.circle(8, 90)
#hintergrund.end_fill()

animiere()
screen.update()
turtle.done()