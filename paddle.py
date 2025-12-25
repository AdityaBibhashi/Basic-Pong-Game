from turtle import Turtle
MOVE_DISTANCE = 20

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid= 4, stretch_len= 0.5)
        self.penup()
        self.goto(position, 0)
        self.goto(position, 0)

    def paddle_up(self):
        if self.ycor() < 380 :
            y_cor = self.ycor() + MOVE_DISTANCE
            self.goto(self.xcor(), y_cor)

    def paddle_down(self):
        if self.ycor() > -380:
            y_cor = self.ycor() - MOVE_DISTANCE
            self.goto(self.xcor(), y_cor)
