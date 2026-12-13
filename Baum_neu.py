#import turtle
import math
from config import *
import random

def geschwungenes_dreieck_zeichnen(t, farbe, radius_groesse=250, winkel_steile=25, winkelabweichung=30, bogen_winkel=50, neigung=0):
    global position_x
    position_x = t.xcor()
    global position_y
    position_y = t.ycor()

    t.fillcolor(farbe)
    t.begin_fill()
    t.setheading(270 + winkelabweichung - neigung)
    t.circle(radius_groesse, winkel_steile)
    ecke_rechts = t.pos()
    t.penup()
    t.goto(position_x, position_y)
    t.pendown()
    t.setheading(90 - winkelabweichung - neigung)
    t.circle(radius_groesse, -1 * winkel_steile)

    #Abstand zwischen ecke rechts und links
    global abstand
    abstand = t.distance(ecke_rechts)

    #findet radius r für Großen kreis für beide Ecken damit Kreisbogen durch beide punkte (Ecken) läuft und winkel "Bogen_winkel" hat, kommt von sin(a) = Gk/Hy und Hy = r, Gk = abstand/2
    global bogen_radius
    bogen_radius = abstand / (2 * math.sin(math.radians(bogen_winkel / 2)))

    #Ding unten, in der mitte anhalten um tiefsten y wert zu bekommen
    t.setheading(-neigung - bogen_winkel / 2)
    t.circle(bogen_radius, bogen_winkel / 2)
    tiefster_y = t.ycor()
    global hoehe
    hoehe = position_y - tiefster_y
    t.circle(bogen_radius, bogen_winkel / 2)
    t.end_fill()


def Baum_neu_zeichnen(t, pos, farbe, startgroese, outline=None, wind=0, Anzahl_layers=4):
    t.penup()
    t.goto(pos[0], pos[1])
    t.pendown()
    t.pencolor(outline if outline else farbe)
    start_x = t.xcor()
    aktuelle_y = t.ycor()

    for i in range(Anzahl_layers):
        neigung = wind * i * 0.5
        aktuelle_groesse = startgroese - 0.2 * startgroese * i

        t.penup()
        t.goto(start_x + wind * i, aktuelle_y)
        t.pendown()
        geschwungenes_dreieck_zeichnen(t, farbe, aktuelle_groesse, neigung=neigung)
        aktuelle_y += hoehe * 0.3

        if i == Anzahl_layers - 1:
            mein_random = random.Random(f"{random_allgemein_seed}_{round(pos[0])}_{round(pos[1])}")
            if mein_random.randint(1,100) >= 35:# macht das wie seed nur das es das andere nicht beeinflusst von random
                t.penup()
                t.goto(position_x, position_y)
                t.pendown()
                t.pencolor("White")
                geschwungenes_dreieck_zeichnen(t, "White", aktuelle_groesse, winkel_steile=10, neigung=neigung)

            t.end_fill()