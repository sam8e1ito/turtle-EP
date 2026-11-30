import turtle
import time

from config import Baum_hintergrund

screen = turtle.Screen()
#screen.tracer(0)
screen.title("Weihnachtskarte")
screen.bgcolor("White")
screen.setup(width=1500, height=780, startx=0, starty=0)
screen.tracer(0)
turtle.hideturtle()

turtle_schrift = turtle.Turtle()

def merry_zeichnen(pos, farbe):
    #M malen
    turtle_schrift.penup()
    turtle_schrift.goto(pos)
    turtle_schrift.pensize(5)
    turtle_schrift.color(farbe)
    turtle_schrift.pendown()
    for i in range(3):
        turtle_schrift.setheading(70)
        turtle_schrift.circle(-20, 100)
        position = turtle_schrift.pos()
        turtle_schrift.setheading(270)
        turtle_schrift.circle(-200, 15)
        turtle_schrift.penup()
        turtle_schrift.goto(position[0], position[1]-10)
        turtle_schrift.pendown()

    turtle_schrift.penup()
    turtle_schrift.setheading(0)
    turtle_schrift.forward(70)
    turtle_schrift.setheading(270)
    turtle_schrift.forward(15)
    turtle_schrift.pendown()

    #e malen
    turtle_schrift.setheading(90)
    position_e = turtle_schrift.pos()
    turtle_schrift.circle(30, 300)
    turtle_schrift.penup()
    turtle_schrift.goto(position_e[0], position_e[1])
    turtle_schrift.pendown()
    turtle_schrift.setheading(175)
    turtle_schrift.forward(60)

    turtle_schrift.right(180)
    turtle_schrift.penup()
    turtle_schrift.forward(75)
    turtle_schrift.right(90)
    turtle_schrift.forward(30)
    turtle_schrift.pendown()
    position_r = turtle_schrift.pos()

    #R malen
    for i in range(2):
        turtle_schrift.setheading(85)
        turtle_schrift.forward(60)
        turtle_schrift.forward(-20)
        turtle_schrift.circle(-20, 120)
        turtle_schrift.penup()
        turtle_schrift.goto(position_r[0]+45, position_r[1])
        turtle_schrift.pendown()

    turtle_schrift.penup()
    turtle_schrift.setheading(0)
    turtle_schrift.forward(50)
    turtle_schrift.setheading(90)
    turtle_schrift.forward(10)
    turtle_schrift.setheading(60)

    #Y malen
    turtle_schrift.pendown()
    turtle_schrift.forward(-25)
    turtle_schrift.forward(80)
    turtle_schrift.penup()
    turtle_schrift.forward(-30)
    turtle_schrift.pendown()
    turtle_schrift.setheading(130)
    turtle_schrift.forward(30)


turtle_schrift.pensize(2)
screen.colormode(255)

#eigene funktion anstatt time.sleep , die nur die eine turtle kurz freezen lässt
def schrittweise_abspielen(anzahl, pause_ms, aktion, i=0):
    if i >= anzahl:
        return
    aktion(i)
    screen.ontimer(
        lambda: schrittweise_abspielen(anzahl, pause_ms, aktion, i + 1),
        pause_ms
    )

def farbverlauf_machen(start_farbe, end_farbe, schritte,pos=(0,0), pause_ms=100):
    turtle_schrift.penup()
    turtle_schrift.goto(pos)
    turtle_schrift.pendown()
    r,g,b = start_farbe
    r_ende,g_ende,b_ende = end_farbe

    wechsel_r = (r_ende - r) / (schritte - 1)
    wechsel_g = (g_ende - g) / (schritte - 1)
    wechsel_b = (b_ende - b) / (schritte - 1)

    def ein_schritt(i):
        nonlocal r,g,b
        turtle_schrift.clear()
        merry_zeichnen((pos), (round(r),round(g),round(b)))
        screen.update()
        r += wechsel_r
        g += wechsel_g
        b += wechsel_b


    schrittweise_abspielen(schritte, pause_ms, ein_schritt)


