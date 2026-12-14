import turtle
import random

t = turtle.Turtle()
t.hideturtle()


def geschenk_zeichnen(pos, size, color1, color2, color3):
    t.penup()
    t.goto(pos)
    t.pencolor(color1)
    t.pendown()
    #viereck machen
    t.setheading(0)
    t.fillcolor(color1)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.penup()
    # dinger in der mitte oben
    segmente_size = size/10
    t.setheading(0)
    t.forward(segmente_size*4)
    t.pendown()
    t.fillcolor(color2)
    t.begin_fill()
    position_für_schleife = t.pos()
    for _ in range(2):
        t.forward(segmente_size*2)
        t.right(90)
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.penup()
    t.goto(pos)
    t.setheading(270)
    t.forward(segmente_size*4)
    t.fillcolor(color2)
    t.begin_fill()
    for _ in range(2):
        t.forward(segmente_size*2)
        t.left(90)
        t.forward(size)
        t.left(90)
    t.end_fill()
    #schleifen oben
    t.penup()
    t.setheading(0)
    t.goto(position_für_schleife)
    t.forward(15)
    t.pendown()
    t.pensize(4)
    t.pencolor(color3)
    t.setheading(0)
    for _ in range(2):
        t.circle(20, 90)
        t.circle(5, 90)
    t.penup()
    t.goto(position_für_schleife)
    t.setheading(180)
    t.forward(0)
    t.setheading(0)
    t.pendown()
    for _ in range(2):
        t.circle(20, -90)
        t.circle(5, -90)




def geschenke_zeichnen(amount=20):
    farbkombis = [
        ("#C81D25", "#F4C430", "#F4C430"),  # Rot mit Gold
        ("#1E4D45", "#C81D25", "#E83A3A"),  # Dunkelgrün mit Rot
        ("#2B5B84", "#F7F7F7", "#CCCCCC"),  # Blau mit Weiß
        ("#F4C430", "#C81D25", "#C81D25"),  # Gold mit Rot
        ("#8E1218", "#1E7A4C", "#2BA866"),  # Dunkelrot mit Grün
        ("#F7F7F7", "#C81D25", "#C81D25"),  # Weiß mit Rot
    ]

    geschenke_liste = []
    abstand = 1480 / amount
    boden_y = -388

    for i in range(amount):
        size = random.randint(70, 140)
        x = -750 + i * abstand + random.uniform(-12, 12)
        x = max(-750, min(750 - size, x))
        y = boden_y + size
        farben = random.choice(farbkombis)
        geschenke_liste.append((size, x, y, farben))

    geschenke_liste.sort(reverse=True)

    for size, x, y, farben in geschenke_liste:
        geschenk_zeichnen((x, y), size, farben[0], farben[1], farben[2])
