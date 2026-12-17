#import turtle
#import math
#from config import *
#from formen import *
from Baum_neu import *
from schrift import *
from snowflakes import Snowflake
from Bildschirm_2 import *
from geschenke import *
from schrift_2 import *
import os

try:
    import winsound
    Hat_Sound = True
except ImportError:
    Hat_Sound = False

if Hat_Sound:
    pfad = os.path.join(os.path.dirname(__file__), "Jingle_Bells_(instrumental_-_lyrics).wav")
    winsound.PlaySound(pfad, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)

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

kreis_turtle = turtle.Turtle()
kreis_turtle.speed(0)
kreis_turtle.hideturtle()

schlitten_turtle = turtle.Turtle()
schlitten_turtle.speed(0)
schlitten_turtle.hideturtle()
schlitten_x = -1050
schlitten_y_offset = 0
periode_schlitten = random.uniform(0.5, 2)

# Kreis für Die Mitte
def Kreis_fuer_mitte(radius=300, pos=(0,150)):
    kreis_turtle.clear()
    kreis_turtle.penup()
    kreis_turtle.goto(pos)
    kreis_turtle.setheading(180)
    kreis_turtle.pendown()
    kreis_turtle.pencolor(Kreisfarbe)
    #farbe in mitte
    kreis_turtle.fillcolor(Kreisfarbe)
    kreis_turtle.begin_fill()
    kreis_turtle.circle(radius)
    kreis_turtle.end_fill()


Kreis_fuer_mitte()

# Baum Hintergrund 1
for i in range(6):
    posx_Baum = -750 + 250 * i
    posx_Baum_klein = -600 + 250 * i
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

schneeflocken = []
for _ in range(60):
    x_schneeflocken = random.uniform(-750, 750)
    y_schneeflocken = random.uniform(-390, 390)
    groese_schneeflocken = random.uniform(10, 25)

    flocke = Snowflake(size=groese_schneeflocken, pos=(x_schneeflocken, y_schneeflocken))
    flocke.fall_speed = random.uniform(1.0, 3.0)
    schneeflocken.append(flocke)

def schneeflocken_zeichnen(farbe="#ffffff"):
    for schneeflocke in schneeflocken:
        schneeflocke.clear()
        x_schneeflocken, y_schneeflocken = schneeflocke.pos
        y_schneeflocken -= schneeflocke.fall_speed
        if y_schneeflocken < -400:
            y_schneeflocken = 400
        schneeflocke.pos = (x_schneeflocken, y_schneeflocken)
        schneeflocke.render(color=farbe)

durchlauf = 0
feiertage_schritt = 0

def alles_animieren():
    global zeit
    global schrift_schritt
    global schlitten_x
    global schlitten_y_offset
    global periode_schlitten
    vordergrund.clear()
    vordergrund.pensize(2)
    global durchlauf
    global feiertage_schritt

    if zeit <= 82.9:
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

        schneeflocken_zeichnen()
    else:
        schneeflocken_zeichnen("#808080")

    if 83 > zeit > 70:
        Kreis_fuer_mitte(300 + (zeit - 70) * 50, (0,180+ (zeit-70) *50 ))

    if zeit > 83:
        schlitten_turtle.clear()
        schlitten_y = math.sin(periode_schlitten * zeit) * 25
        schlitten_zeichnen(schlitten_turtle, schlitten_x, schlitten_y + schlitten_y_offset, zeit)
        schlitten_x += 6
        if durchlauf == 0:
            hintergrund_screen2()
            Schnemaenner_zeichnen()
            geschenke_zeichnen(15)
            durchlauf += 1

        if feiertage_schritt <= 100:
            ct_schoene.clear()
            ct_feiertage.clear()
            schoene_zeichnen((-1042 + feiertage_schritt * 9, 40), (184, 20, 20), ct_schoene)
            feiertage_zeichnen((804 - feiertage_schritt * 10, -45), (184, 20, 20), ct_feiertage)
            feiertage_schritt += 1

        if schlitten_x > 1050:
            schlitten_x = -1050
            schlitten_y_offset = random.uniform(200, 260)

    screen.update()
    zeit += 0.1
    screen.ontimer(alles_animieren, 20)

screen.tracer(0)

alles_animieren()
turtle.done()
