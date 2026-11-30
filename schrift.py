import turtle

screen = turtle.Screen()
screen.colormode(255)

ct_merry = turtle.Turtle()
ct_merry.hideturtle()

ct_christ = turtle.Turtle()
ct_christ.hideturtle()

ct_mas = turtle.Turtle()
ct_mas.hideturtle()


def merry_zeichnen(pos, farbe, t=ct_merry):
    t.penup()
    t.goto(pos)
    t.pensize(5)
    t.color(farbe)
    t.pendown()
    # M malen
    for i in range(3):
        t.setheading(70)
        t.circle(-20, 100)
        position = t.pos()
        t.setheading(270)
        t.circle(-200, 15)
        t.penup()
        t.goto(position[0], position[1]-10)
        t.pendown()

    t.penup()
    t.setheading(0)
    t.forward(70)
    t.setheading(270)
    t.forward(15)
    t.pendown()

    # e malen
    t.setheading(90)
    position_e = t.pos()
    t.circle(30, 300)
    t.penup()
    t.goto(position_e[0], position_e[1])
    t.pendown()
    t.setheading(175)
    t.forward(60)

    t.right(180)
    t.penup()
    t.forward(75)
    t.right(90)
    t.forward(30)
    t.pendown()
    position_r = t.pos()

    # R malen
    for i in range(2):
        t.setheading(85)
        t.forward(60)
        t.forward(-20)
        t.circle(-20, 120)
        t.penup()
        t.goto(position_r[0]+45, position_r[1])
        t.pendown()

    t.penup()
    t.setheading(0)
    t.forward(50)
    t.setheading(90)
    t.forward(10)
    t.setheading(60)

    # Y malen
    t.pendown()
    t.forward(-25)
    t.forward(80)
    t.penup()
    t.forward(-30)
    t.pendown()
    t.setheading(130)
    t.forward(30)


def Christ_zeichnen(pos, farbe, t=ct_christ):
    t.color(farbe)
    t.penup()
    t.goto(pos)
    t.pensize(5)
    t.pendown()
    # C malen
    t.circle(30, -180)
    t.penup()
    t.goto(pos)
    t.setheading(0)
    t.forward(20)
    t.pendown()
    # h malen
    t.setheading(88)
    t.forward(80)
    t.forward(-50)
    t.circle(-18, 180)
    t.forward(30)
    t.setheading(0)
    t.penup()
    t.forward(20)
    t.pendown()
    # R malen
    t.setheading(85)
    t.forward(60)
    t.forward(-20)
    t.circle(-20, 120)
    t.penup()
    t.setheading(270)
    t.forward(55)
    t.setheading(0)
    t.forward(13)
    t.pendown()
    # i zeichnen
    t.setheading(86)
    t.forward(50)
    t.penup()
    t.forward(10)
    t.right(90)
    t.forward(3)
    t.fillcolor(farbe)
    t.begin_fill()
    t.circle(4, 360)
    t.end_fill()
    t.penup()
    t.setheading(0)
    t.forward(35)
    # s zeichnen
    t.pendown()
    t.setheading(180)
    t.circle(15, 170)
    t.circle(-15, 220)
    t.penup()
    t.setheading(0)
    t.forward(68)
    t.pendown()
    # t zeichnen
    t.setheading(90)
    t.circle(10, -180)
    t.setheading(87)
    t.forward(60)
    t.forward(-20)
    t.right(90)
    t.forward(15)
    t.forward(-30)


def mas_zeichnen(pos, farbe, t=ct_mas):
    t.color(farbe)
    t.penup()
    t.goto(pos)
    t.pensize(5)
    t.pendown()
    # m zeichnen
    for i in range(3):
        t.setheading(70)
        t.circle(-20, 100)
        position_ct = t.pos()
        t.setheading(270)
        t.circle(-200, 15)
        t.penup()
        t.goto(position_ct[0], position_ct[1]-10)
        t.pendown()
    # a zeichnen
    t.penup()
    t.setheading(0)
    t.forward(20)
    t.setheading(90)
    t.pendown()
    t.circle(-20, 180)
    t.setheading(265)
    t.forward(50)
    t.setheading(180)
    t.forward(20)
    t.circle(-15, 180)
    t.forward(20)
    t.setheading(90)
    t.penup()
    t.forward(40)
    t.right(90)
    t.forward(45)
    # S zeichnen
    t.pendown()
    t.setheading(180)
    t.circle(18, 170)
    t.circle(-18, 220)
    t.penup()
    t.setheading(0)
    t.forward(68)
    t.pendown()


def schrittweise_abspielen(anzahl, pause_ms, aktion, i=0):
    if i >= anzahl:
        return
    aktion(i)
    screen.ontimer(
        lambda: schrittweise_abspielen(anzahl, pause_ms, aktion, i + 1),
        pause_ms
    )


def farbverlauf_machen(zeichen_funktion, ziel_turtle, start_farbe, end_farbe, schritte, pos=(0, 0), pause_ms=100):
    r, g, b = start_farbe
    r_ende, g_ende, b_ende = end_farbe

    wechsel_r = (r_ende - r) / (schritte - 1)
    wechsel_g = (g_ende - g) / (schritte - 1)
    wechsel_b = (b_ende - b) / (schritte - 1)

    def ein_schritt(i):
        nonlocal r, g, b
        ziel_turtle.clear()
        zeichen_funktion(pos, (round(r), round(g), round(b)), ziel_turtle)
        screen.update()
        r += wechsel_r
        g += wechsel_g
        b += wechsel_b

    schrittweise_abspielen(schritte, pause_ms, ein_schritt)


if __name__ == "__main__":
    screen.setup(width=1500, height=780, startx=0, starty=0)
    screen.tracer(0)
    farbverlauf_machen(merry_zeichnen, ct_merry, (0, 0, 0), (200, 0, 0), 30, pos=(-150, 300), pause_ms=50)
    farbverlauf_machen(Christ_zeichnen, ct_christ, (0, 0, 0), (0, 150, 0), 30, pos=(-150, 180), pause_ms=50)
    farbverlauf_machen(mas_zeichnen, ct_mas, (0, 0, 0), (218, 165, 32), 30, pos=(-10, -10), pause_ms=50)
    turtle.done()
