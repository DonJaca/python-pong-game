from turtle import Screen

from scoreboard import Scoreboard
from ball import Ball
from paddle import Paddle
import time
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Paddle")
screen.tracer(0)

user_paddle = Paddle(-350)
computer_paddle = Paddle(350)
ball = Ball()
scoreboard = Scoreboard()
screen.listen()
screen.onkey(user_paddle.move_up, "w")
screen.onkey(user_paddle.move_down, "s")
screen.onkey(computer_paddle.move_up, "Up")
screen.onkey(computer_paddle.move_down, "Down")

is_game_on = True
while is_game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()
    if  ball.distance(user_paddle) < 50 and ball.xcor() <-330 or ball.distance(computer_paddle) < 50 and ball.xcor() >330:
        ball.bounce_paddle()
        ball.move_speed *= 0.9
    if ball.xcor() > 380:
        ball.goto(0,0)
        ball.move_speed = 0.1
        scoreboard.score_add_computer()
        screen.update()
    if ball.xcor() < -380:
        ball.goto(0,0)
        ball.move_speed = 0.1
        scoreboard.score_add_user()
        screen.update()
screen.exitonclick()
