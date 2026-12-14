import turtle

class Snowflake(turtle.Turtle):
    def __init__(self, size, pos, color="#ffffff"):
        super().__init__(visible=False)
        self.size = size
        self.pos = tuple(pos)
        self.color(color)
        self.speed("fastest")
        self.hideturtle()

    def render(self, color="ffffff"):
        """Draw the snowflake centered at ``pos`` in turtle canvas coordinates."""
        self.penup()
        self.pencolor(color)
        self.goto(self.pos)  # goto uses absolute canvas coordinates
        self.setheading(0)
        self.pendown()

        for _ in range(6):
            self.forward(self.size / 2)
            self.backward(self.size / 2)
            self.right(60)

        self.penup()

