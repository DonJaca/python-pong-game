from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.user_score = 0
        self.computer_score = 0
        self.hideturtle()
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(f"{self.user_score} ", align="center", font=("Arial", 70, "normal"))
        self.goto(100, 200)
        self.write(f"{self.computer_score} ", align="center", font=("Arial", 70, "normal"))
    def score_add_user(self):
        self.user_score += 1
        self.update_scoreboard()
    def score_add_computer(self):
        self.computer_score += 1
        self.update_scoreboard()