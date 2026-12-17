import turtle

screen = turtle.Screen()
screen.colormode(255)

ct_schoene = turtle.Turtle()
ct_schoene.hideturtle()

ct_feiertage = turtle.Turtle()
ct_feiertage.hideturtle()


def schoene_zeichnen(pos, farbe, t=ct_schoene):
    t.color(farbe)
    t.pensize(5)
    bx, by = pos

    # S malen
    t.penup()
    t.goto(bx + 29, by + 68)
    t.setheading(150)
    t.pendown()
    t.circle(18, 210)
    t.circle(-18, 225)
    bx += 48

    # c malen
    t.penup()
    t.goto(bx + 37, by + 37)
    t.setheading(135)
    t.pendown()
    t.circle(22, 270)
    bx += 45

    # h malen
    t.penup()
    t.goto(bx + 2, by)
    t.setheading(88)
    t.pendown()
    t.forward(72)
    t.forward(-46)
    t.setheading(90)
    t.circle(-16, 180)
    t.forward(26)
    bx += 45

    # ö malen
    t.penup()
    t.goto(bx + 22, by)
    t.setheading(0)
    t.pendown()
    t.circle(22)
    t.penup()
    t.goto(bx + 14, by + 55)
    t.dot(9)
    t.goto(bx + 30, by + 55)
    t.dot(9)
    bx += 54

    # n malen
    t.penup()
    t.goto(bx + 2, by)
    t.setheading(88)
    t.pendown()
    t.forward(44)
    t.forward(-18)
    t.setheading(90)
    t.circle(-16, 180)
    t.forward(26)
    bx += 45

    # e malen
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(90)
    t.pendown()
    t.circle(22, 305)
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(176)
    t.pendown()
    t.forward(43)


def feiertage_zeichnen(pos, farbe, t=ct_feiertage):
    t.color(farbe)
    t.pensize(5)
    bx, by = pos

    # F malen
    t.penup()
    t.goto(bx + 2, by)
    t.setheading(87)
    t.pendown()
    t.forward(70)
    t.setheading(0)
    t.forward(36)
    t.penup()
    t.goto(bx + 4, by + 38)
    t.setheading(0)
    t.pendown()
    t.forward(28)
    bx += 47

    # e malen
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(90)
    t.pendown()
    t.circle(22, 305)
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(176)
    t.pendown()
    t.forward(43)
    bx += 54

    # i malen
    t.penup()
    t.goto(bx + 2, by)
    t.setheading(87)
    t.pendown()
    t.forward(43)
    t.penup()
    t.goto(bx + 5, by + 55)
    t.dot(9)
    bx += 18

    # e malen
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(90)
    t.pendown()
    t.circle(22, 305)
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(176)
    t.pendown()
    t.forward(43)
    bx += 54

    # r malen
    t.penup()
    t.goto(bx + 2, by)
    t.setheading(86)
    t.pendown()
    t.forward(44)
    t.forward(-14)
    t.circle(-15, 125)
    bx += 36

    # t malen
    t.penup()
    t.goto(bx + 14, by + 62)
    t.setheading(268)
    t.pendown()
    t.forward(52)
    t.setheading(270)
    t.circle(10, 160)
    t.penup()
    t.goto(bx + 2, by + 42)
    t.setheading(0)
    t.pendown()
    t.forward(26)
    bx += 38

    # a malen
    t.penup()
    t.goto(bx + 6, by + 30)
    t.setheading(90)
    t.pendown()
    t.circle(-15, 180)
    t.setheading(268)
    t.forward(30)
    t.setheading(180)
    t.forward(20)
    t.circle(-12, 180)
    t.forward(20)
    bx += 46

    # g malen
    t.penup()
    t.goto(bx + 21, by + 2)
    t.setheading(0)
    t.pendown()
    t.circle(21)
    t.penup()
    t.goto(bx + 42, by + 44)
    t.setheading(270)
    t.pendown()
    t.forward(50)
    t.circle(-18, 160)
    bx += 52

    # e malen
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(90)
    t.pendown()
    t.circle(22, 305)
    t.penup()
    t.goto(bx + 44, by + 22)
    t.setheading(176)
    t.pendown()
    t.forward(43)