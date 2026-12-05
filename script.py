#import turtle
#import math
#import random
#from config import *
#from formen import *
from Baum_neu import *
from schrift import *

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
hintergrund.pencolor(Kreisfarbe)
# Kreis füllen farbe
hintergrund.fillcolor(Kreisfarbe)
hintergrund.begin_fill()
hintergrund.circle(300)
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
schrift_schritt = 0

def animieren():
    global zeit
    global schrift_schritt
    vordergrund.clear()
    vordergrund.pensize(2)

    # Baum Fordergrund Links
    for j in range(4):
        posx_Baum_fordergrund = -670 + 130 * j
        groese_absteigend = 520 - 50 * j
        wind = math.sin(zeit + j * 0.6) * 5
        Baum_neu_zeichnen(vordergrund, (posx_Baum_fordergrund, -210 + j*0.1*-210), Baum_fordergrund, groese_absteigend, "#1E4D45", wind)

    # Baum Fordergrund Rechts
    for i in range(4):
        groese_aufsteigend = 520 - 50 * i
        posx_Baum_fordergrund = 670 - 130 * i
        wind = math.cos(zeit + i * 0.6) * 5
        Baum_neu_zeichnen(vordergrund, (posx_Baum_fordergrund, -210 + i*0.1*-210), Baum_fordergrund, groese_aufsteigend, "#1E4D45", wind)

    if schrift_schritt < 100:
        ct_merry.clear()
        ct_christ.clear()
        ct_mas.clear()
        merry_zeichnen((-150, 600 - schrift_schritt * 3), (254, 248, 226), ct_merry)
        Christ_zeichnen((-750 + schrift_schritt * 5.4, 180), (254, 248, 226), ct_christ)
        mas_zeichnen((750 - schrift_schritt * 7.3, 220), (254, 248, 226), ct_mas)
        schrift_schritt += 1
    elif schrift_schritt == 100:
        farbverlauf_machen(merry_zeichnen, ct_merry, (254, 248, 226), (184, 20, 20), 300, pos=(-150, 300))
        farbverlauf_machen(Christ_zeichnen, ct_christ, (254, 248, 226), (184, 20, 20), 300, pos=(-210, 180))
        farbverlauf_machen(mas_zeichnen, ct_mas, (254, 248, 226), (184, 20, 20), 300, pos=(20, 220))
        schrift_schritt += 1

    screen.update()
    zeit += 0.1
    screen.ontimer(animieren, 20)

#merry schhrift


screen.tracer(0)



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

animieren()
screen.update()
turtle.done()