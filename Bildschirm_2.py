import math
import random
import turtle
from config import *
from geschenke import geschenke_zeichnen
from Baum_neu import Baum_neu_zeichnen

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def rentier_zeichnen(t, rx, ry, bewegung, ist_rudolph=False):
  # Hinterbeine
  t.pensize(6)
  t.pencolor(Hinterbeinfarbe)
  t.penup()
  # Alles mit z.b reentier_x -18 ist weil reentier x die pos allgemein in der mitte ist von dem körper aber Beine sind z.B bisschen weiter unten
  t.goto(rx - 18, ry - 15)
  t.pendown()
  t.goto(rx - 20 + bewegung, ry - 15)

  t.penup()
  t.goto(rx + 15, ry - 15)
  t.pendown()
  t.goto(rx + 18 - bewegung, ry - 48)

  # Vordere Beine
  t.pencolor(Vorderbeinfarbe)
  t.penup()
  t.goto(rx - 28, ry - 15)
  t.pendown()
  t.goto(rx - 32 - bewegung, ry - 48)

  t.penup()
  t.goto(rx + 25, ry - 15)
  t.pendown()
  t.goto(rx + 28 + bewegung, ry - 48)

  # Körper (einfach Viereck)
  t.pensize(2)
  t.pencolor(Körper_umrandungsfarbe)
  t.fillcolor(Körper_farbe)
  t.penup()
  t.goto(rx - 35, ry - 15)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  for _ in range(2):
    t.forward(70)
    t.left(90)
    t.forward(30)
    t.left(90)
  t.end_fill()

  # schwanz
  t.penup()
  t.goto(rx - 35, ry + 10)
  t.pendown()
  t.begin_fill()
  t.goto(rx - 48, ry + 18)
  t.goto(rx - 35, ry + 2)
  t.goto(rx - 35, ry + 10)
  t.end_fill()
  # Hals
  t.penup()
  t.goto(rx + 20, ry + 10)
  t.pendown()
  t.begin_fill()
  t.goto(rx + 35, ry + 10)
  t.goto(rx + 46, ry + 36)
  t.goto(rx + 31, ry + 38)
  t.goto(rx + 20, ry + 10)
  t.end_fill()
  # Kopf
  t.penup()
  t.goto(rx + 46, ry + 28)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  t.circle(14)
  t.end_fill()
  # Geweih
  t.pensize(3)
  t.pencolor(Geweihfarbe)
  t.penup()
  t.goto(rx + 42, ry + 54)
  t.pendown()
  t.goto(rx + 30, ry + 76)
  t.penup()
  t.goto(rx + 36, ry + 65)
  t.pendown()
  t.goto(rx + 46, ry + 70)
  t.penup()
  t.goto(rx + 48, ry + 54)
  t.pendown()
  t.goto(rx + 50, ry + 72)
  # Rotes Halsband
  t.pensize(5)
  t.pencolor(Halsbandfarbe)
  t.penup()
  t.goto(rx + 25, ry + 18)
  t.pendown()
  t.goto(rx + 40, ry + 16)
  # Auge und Nase
  t.penup()
  t.goto(rx + 50, ry + 45)
  t.dot(5, Rentier_augenfarbe)
  t.goto(rx + 60, ry + 41)
  if ist_rudolph:
    t.dot(10, Rudolph_nasenfarbe)
  else:
    t.dot(7, Rentier_nasenfarbe)


def schlitten_zeichnen(t, x, y, zeit=0):
  bewegung = math.sin(zeit * 3) * 12

  # --- RENTIERE ---
  rentier_zeichnen(t, x + 80, y + 10, bewegung, False)
  rentier_zeichnen(t, x + 220, y + 20, -bewegung, True)

  # --- KUFEN ---
  t.pensize(6)
  t.pencolor(Kufenfarbe)
  t.penup()
  t.goto(x - 220, y - 60)
  t.setheading(0)
  t.pendown()
  t.forward(180)
  t.circle(25, 160)

  # Stützen unter dem Schlitten
  t.penup()
  t.goto(x - 190, y - 60)
  t.pendown()
  t.goto(x - 190, y - 30)

  t.penup()
  t.goto(x - 80, y - 60)
  t.pendown()
  t.goto(x - 80, y - 30)

  # --- GESCHENKESACK ---
  t.pensize(2)
  t.pencolor(Geschenkesack_umrandungsfarbe)
  t.fillcolor(Geschenkesack_farbe)
  t.penup()
  t.goto(x - 185, y - 25)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  t.circle(35)
  t.end_fill()

  # Kleines Geschenk am Sack
  t.pencolor(Geschenk_umrandungsfarbe)
  t.fillcolor(Geschenk_farbe)
  t.penup()
  t.goto(x - 175, y + 20)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  for _ in range(4):
    t.forward(25)
    t.left(90)
  t.end_fill()

  # --- WEIHNACHTSMANN ---
  # Körper (rot)
  t.pencolor(Mantel_umrandungsfarbe)
  t.fillcolor(Mantelfarbe)
  t.penup()
  t.goto(x - 120, y - 25)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  t.circle(32)
  t.end_fill()

  # Gürtel
  t.pensize(8)
  t.pencolor(Gürtelfarbe)
  t.penup()
  t.goto(x - 150, y + 10)
  t.pendown()
  t.goto(x - 90, y + 10)
  t.penup()
  t.goto(x - 108, y + 10)
  t.dot(12, Gürtelschnallenfarbe)

  # Kopf
  t.pensize(2)
  t.pencolor(Gesicht_umrandungsfarbe)
  t.fillcolor(Gesichtsfarbe)
  t.penup()
  t.goto(x - 120, y + 38)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  t.circle(18)
  t.end_fill()

  # Bart (mit grauem Rand damit man ihn auf Weiß sieht)
  t.pencolor(Bart_umrandungsfarbe)
  t.fillcolor(Bartfarbe)
  t.penup()
  t.goto(x - 134, y + 50)
  t.pendown()
  t.begin_fill()
  t.goto(x - 103, y + 52)
  t.goto(x - 115, y + 22)
  t.goto(x - 134, y + 50)
  t.end_fill()

  # Auge
  t.penup()
  t.goto(x - 112, y + 59)
  t.dot(6, Weihnachtsmann_augenfarbe)

  # Mütze
  t.pencolor(Mützen_umrandungsfarbe)
  t.fillcolor(Mützenfarbe)
  t.penup()
  t.goto(x - 138, y + 66)
  t.pendown()
  t.begin_fill()
  t.goto(x - 102, y + 66)
  t.goto(x - 136, y + 96)
  t.goto(x - 138, y + 66)
  t.end_fill()

  # Weißer Mützenrand
  t.pencolor(Mützenrand_umrandungsfarbe)
  t.fillcolor(Mützenrand_farbe)
  t.penup()
  t.goto(x - 140, y + 63)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  for _ in range(2):
    t.forward(40)
    t.left(90)
    t.forward(8)
    t.left(90)
  t.end_fill()

  # ding oben mütze
  t.penup()
  t.goto(x - 138, y + 91)
  t.setheading(0)
  t.pendown()
  t.begin_fill()
  t.circle(6)
  t.end_fill()

  # Arm und Handschuh
  t.pensize(10)
  t.pencolor(Armfarbe)
  t.penup()
  t.goto(x - 118, y + 30)
  t.pendown()
  t.goto(x - 80, y + 24)
  t.penup()
  t.goto(x - 78, y + 24)
  t.dot(14, Handschuhfarbe)

  # SCHLITTEN MIT WEIHNACHTSMANN DER EIN TEIL ÜBERDECKT (sozusagen)
  t.pensize(3)
  t.pencolor(Schlitten_umrandungsfarbe)
  t.fillcolor(Schlittenfarbe)
  t.penup()
  t.goto(x - 220, y - 30)
  t.pendown()
  t.begin_fill()
  t.goto(x - 60, y - 30)
  t.goto(x - 45, y + 10)
  t.goto(x - 60, y + 10)
  t.goto(x - 75, y - 5)
  t.goto(x - 165, y - 5)
  t.goto(x - 205, y + 30)
  t.goto(x - 225, y + 30)
  t.goto(x - 220, y - 30)
  t.end_fill()

  # ZÜGEL
  t.pensize(2)
  t.pencolor(Zügelfarbe)
  t.penup()
  t.goto(x - 78, y + 24)
  t.pendown()
  t.goto(x + 115, y + 28)
  t.goto(x + 255, y + 38)

  # Untere Leine vom Schlitten
  t.penup()
  t.goto(x - 52, y + 2)
  t.pendown()
  t.goto(x + 110, y + 24)
  t.goto(x + 250, y + 34)

def Schneemann_zeichnen(pos, size, layers=3, color="White"):
  t.hideturtle()
  x, y = pos

  for i in range(layers):
    radius = size * (0.75 ** i)
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pencolor("gray")
    t.fillcolor(color)
    t.pensize(1)
    t.pendown()
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
    t.penup()

    # Knöpfe und Arme (mittlere Kugel)
    if i == layers - 2:
      knopf = radius * 0.2
      t.goto(x, y + radius - radius * 0.4)
      t.dot(knopf, "Black")
      t.goto(x, y + radius)
      t.dot(knopf, "Black")
      t.goto(x, y + radius + radius * 0.4)
      t.dot(knopf, "Black")

      t.pencolor("brown")
      t.pensize(max(1, radius * 0.08))

      # Rechter Arm
      t.goto(x + radius * 0.9, y + radius * 1.1)
      t.setheading(25)
      t.pendown()
      t.forward(radius * 1.1)
      t.left(35)
      t.forward(radius * 0.35)
      t.backward(radius * 0.35)
      t.right(70)
      t.forward(radius * 0.35)
      t.penup()

      # Linker Arm
      t.goto(x - radius * 0.9, y + radius * 1.1)
      t.setheading(155)
      t.pendown()
      t.forward(radius * 1.1)
      t.left(35)
      t.forward(radius * 0.35)
      t.backward(radius * 0.35)
      t.right(70)
      t.forward(radius * 0.35)
      t.penup()

    # Augen und Nase (Kopf)
    if i == layers - 1:
      auge = radius * 0.25
      t.goto(x - radius * 0.35, y + radius * 1.25)
      t.dot(auge, "Black")
      t.goto(x + radius * 0.35, y + radius * 1.25)
      t.dot(auge, "Black")

      t.goto(x, y + radius * 1.05)
      t.pencolor("orange")
      t.fillcolor("orange")
      t.pensize(1)
      t.pendown()
      t.begin_fill()
      t.goto(x + radius * 0.95, y + radius * 0.92)
      t.goto(x, y + radius * 0.8)
      t.goto(x, y + radius * 1.05)
      t.end_fill()
      t.penup()

    y += 1.7 * radius

def hintergrund_screen2():
  t.hideturtle()
  t.pensize(1)

  # Dezente Bäume im Hintergrund
  for i in range(9):
    x = -680 + i * 170 + random.uniform(-25, 25)
    y = random.uniform(-125, -95)
    groesse = random.uniform(190, 260)
    Baum_neu_zeichnen(t, (x, y), "#E6DFC8", groesse)

  # Kleine Schneehügel am Boden
  huegel = [
    (-600, -890, 380),
    (-300, -865, 360),
    (0, -925, 400),
    (320, -880, 370),
    (620, -890, 380),
  ]
  for hx, hy, r in huegel:
    t.penup()
    t.goto(hx, hy)
    t.setheading(0)
    t.pencolor("#DFD8C4")
    t.fillcolor("White")
    t.pensize(2)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()


def Schnemaenner_zeichnen(amount=10):
  liste = []
  abstand = 1360 / amount

  for i in range(amount):
    x = -680 + abstand / 2 + i * abstand + random.uniform(-30, 30)
    y = random.uniform(-280, -170)
    size = 22 + (-170 - y) * 0.25
    liste.append((y, x, size))

  liste.sort(reverse=True)

  for y, x, size in liste:
    Schneemann_zeichnen((x, y), size, 3)


