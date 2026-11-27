import turtle

class Snowflake(turtle.Turtle):
    def __init__(self, size, pos):
        super().__init__()


        self.size = size
        self.position = pos
        self.bgColor = '#ffffff'
        self.t = turtle.Turtle()




    def render(self):
        self.t.penup()
        self.t.goto(self.position)
        self.t.pendown()

        for _ in range(6):
            self.t.forward(self.size / 2)
            self.t.backward(self.size / 2)
            self.t.right(60)
