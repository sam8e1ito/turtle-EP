import turtle
import math

Baum_fordergrund = "#0F2A26"
Baum_mittelgrund = "#631617"
Baum_hintergrund = "#961E20"
Baum_hintergrund_2 = "#7D1A1C"
Waldbooden = "#261812"


def Dreieck_fuer_Baum_zeichnen(t, size=150, wind=0):
    start_x, start_y = t.pos()
    for i in range(3):
        schritt = round(size / 9)
        aktuelle_size = size - i * schritt
        hoehe = aktuelle_size * (math.sqrt(3) / 2)
        hoch_gehen_distanz = hoehe * 0.55

        t.penup()
        t.goto(start_x + i * (schritt / 2) + i * wind, start_y + i * hoch_gehen_distanz)
        t.pendown()
        t.setheading(60)
        t.begin_fill()
        for j in range(3):
            t.forward(aktuelle_size)
            t.right(120)
        t.end_fill()


def Baum_zeichnen(t, pos, color, size, outline=None, wind=0):
    t.penup()
    t.goto(pos)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(outline if outline else color)
    Dreieck_fuer_Baum_zeichnen(t, size, wind)

######WENN MAN SCREEN.TRACER(0) MACHT WIRD ES DIREKT GEZEICHNET
screen = turtle.Screen()
screen.tracer(0)
screen.title("Weihnachtskarte")
screen.bgcolor("#b81414")
screen.setup(width=1500, height=780, startx=0, starty=0)

hintergrund = turtle.Turtle()
hintergrund.speed(0)

vordergrund = turtle.Turtle()
hintergrund.speed(0)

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

# Kreis für Die Mitte
hintergrund.penup()
hintergrund.goto(0, 150)
hintergrund.setheading(0)
hintergrund.pendown()
hintergrund.pencolor("White")
# Kreis füllen farbe
hintergrund.fillcolor("White")
hintergrund.begin_fill()
for i in range(365):
    hintergrund.forward(4)
    hintergrund.right(1)
hintergrund.end_fill()

# Baum Hintergrund 1
for i in range(6):
    posx_Baum = -750 + 250 * i
    posx_Baum_klein = -600 + 250 * i
    Baum_zeichnen(hintergrund, (posx_Baum, -350), Baum_hintergrund, 150)
    Baum_zeichnen(hintergrund, (posx_Baum_klein, -350), Baum_hintergrund, 90)
# Extra Bäume
Baum_zeichnen(hintergrund, (-820, -320), Baum_hintergrund, 210)
Baum_zeichnen(hintergrund, (-430, -350), Baum_hintergrund, 165)
Baum_zeichnen(hintergrund, (400, -350), Baum_hintergrund, 155)
Baum_zeichnen(hintergrund, (650, -320), Baum_hintergrund, 200)

# Baum_Hintergrund_2
for j in range(6):
    posx_Baum_klein_mittel = -680 + 250 * j
    Baum_zeichnen(hintergrund, (posx_Baum_klein_mittel, -370), Baum_hintergrund_2, 100)
# Baum Hintergrund 3 ( Mittelgrund )
for j in range(5):
    posx_Baum_mittelgrund = -550 + 250 * j
    Baum_zeichnen(hintergrund, (posx_Baum_mittelgrund, -390), Baum_mittelgrund, 150)

zeit = 0


def animiere():
    global zeit
    vordergrund.clear()
    vordergrund.pensize(2)

    # Baum Fordergrund Links
    for i in range(4):
        posx_Baum_fordergrund = -750 + 130 * i
        groese_absteigend = 200 - 20 * i
        wind = math.sin(zeit + i * 0.6) * 5
        Baum_zeichnen(vordergrund, (posx_Baum_fordergrund, -400), Baum_fordergrund, groese_absteigend, "#1E4D45", wind)

    # Baum Fordergrund Rechts
    for i in range(4):
        groese_aufsteigend = 200 - 20 * i
        posx_Baum_fordergrund = 750 - 130 * i - groese_aufsteigend
        wind = math.sin(zeit + i * 0.6) * 5
        Baum_zeichnen(vordergrund, (posx_Baum_fordergrund, -400), Baum_fordergrund, groese_aufsteigend, "#1E4D45", wind)

    screen.update()
    zeit += 0.08
    screen.ontimer(animiere, 20)


animiere()
turtle.done()