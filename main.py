from turtle import Screen
import time
from paddle import Paddle
from ball import Ball
from score import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width= 800, height= 800)
screen.tracer(0)

l_paddle = Paddle(-380)
r_paddle = Paddle(380)
ball = Ball()
score = Scoreboard()
screen.listen()

screen.onkey(l_paddle.paddle_up, "w")
screen.onkey(l_paddle.paddle_down, "s")
screen.onkey(r_paddle.paddle_up, "Up")
screen.onkey(r_paddle.paddle_down, "Down")

is_game_over = True

while is_game_over:
    time.sleep(0.1)
    screen.update()
    ball.move_ball()
    score.update_score()

    #detect collision with top & bottom wall
    if ball.ycor() > 380 or ball.ycor() < -380:
        ball.jump_ball_top_bottom()

    #detect collision with paddles
    # if ball.distance(l_paddle) < 50 and ball.xcor() < -360
    #         or ball.distance(r_paddle) < 50 and ball.xcor() > 360:
    #     ball.jump_ball()
    # or the below code
    if (l_paddle.distance(ball) < 50 and ball.xcor() < -360
            or r_paddle.distance(ball) < 50 and ball.xcor() > 360):
        ball.jump_ball()

    #reset the ball after any paddle misses and update score accordingly

    if ball.xcor() < -380:
        ball.reset_ball()
        score.r_scores()

    if ball.xcor() > 380:
        ball.reset_ball()
        score.l_scores()

screen.exitonclick()