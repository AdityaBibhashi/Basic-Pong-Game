from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move_ball(self):
        x_move = self.xcor() + self.x_move
        y_move = self.ycor() + self.y_move
        self.goto(x_move, y_move)

    def jump_ball(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def jump_ball_top_bottom(self):
        self.y_move *= -1

    def reset_ball(self):
        self.goto(0,0)
        self.move_speed = 0.1
        self.jump_ball()