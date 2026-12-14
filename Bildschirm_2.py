import math
import turtle
from config import *

t = turtle.Turtle()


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