from turtle import Turtle
ALIGNMENT = "center"
FONT = ('Courier', 18, 'normal')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("white")
        self.l_point = 0
        self.r_point = 0

    def update_score(self):
        self.clear()
        self.goto(-300, 360)
        self.write(f"Score : {self.l_point}", align= ALIGNMENT, font= FONT)
        self.goto(300, 360)
        self.write(f"Score : {self.r_point}", align=ALIGNMENT, font=FONT)

    def l_scores(self):
        self.l_point += 1

    def r_scores(self):
        self.r_point += 1