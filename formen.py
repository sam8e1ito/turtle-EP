import math
import random
from config import *

def Dreieck_fuer_Baum_zeichnen(t, size=150, wind=0):
    start_x, start_y = t.pos()
    baum_farbe = t.fillcolor()
    for i in range(3):
        schritt = round(size / 9)
        aktuelle_size = size - i * schritt
        hoehe = aktuelle_size * (math.sqrt(3) / 2)
        hoch_gehen_distanz = hoehe * 0.55

        x_etage = start_x + i * (schritt / 2) + i * wind
        y_etage = start_y + i * hoch_gehen_distanz

        t.penup()
        t.goto(x_etage, y_etage)
        t.pendown()
        t.fillcolor(baum_farbe)
        t.setheading(60)
        t.begin_fill()
        for j in range(3):
            t.forward(aktuelle_size)
            t.right(120)
        t.end_fill()

        schnee_size = aktuelle_size * 0.35
        spitze_x = x_etage + (aktuelle_size / 2)
        spitze_y = y_etage + hoehe

        t.penup()
        t.goto(spitze_x - (schnee_size / 2), spitze_y - (schnee_size * math.sqrt(3) / 2))
        t.pendown()
        random.seed(f"{random_allgemein_seed}_{round(start_x)}_{round(start_y)}_{i}")
        schnee_random = random.randint(1, 100)
        if schnee_random >= 50:
            t.fillcolor("white")
            t.begin_fill()
            t.setheading(60)
            for _ in range(3):
                t.forward(schnee_size)
                t.right(120)
            t.end_fill()

def Baum_zeichnen(t, pos, color, size, outline=None, wind=0):
    t.penup()
    t.goto(pos)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(outline if outline else color)
    Dreieck_fuer_Baum_zeichnen(t, size, wind)

