from turtle import Screen,Turtle
from snake import Snake
from food import Food
from scoreboard import Scorboard
import time

wall = Turtle()

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game.")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scorboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.right, "Right")
screen.onkey(snake.left, "Left")

def line_of_wall():
    wall.color("white")
    wall.penup()
    wall.fd(300)
    wall.left(90)
    wall.pendown()
    wall.fd(300)

    for _ in range(3):
      wall.left(90)
      wall.fd(600)
    wall.left(90)
    wall.fd(300)
    wall.penup()
line_of_wall()

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()


# detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.calculate_score()

    # detected collision with tail
    for segment in snake.segments:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment)<10:
            scoreboard.reset()
            snake.reset()

# collision with wall
    if snake.head.xcor() > 298 or snake.head.xcor() < -298 or snake.head.ycor() > 298 or snake.head.ycor() < -298:
       scoreboard.reset()
       snake.reset()


screen.exitonclick()

