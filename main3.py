import turtle
import random
import time

# --- Screen Setup ---
screen = turtle.Screen()
screen.title("Snake Game")
screen.setup(width=700, height=700)
screen.tracer(0)
screen.bgcolor("#1d1d1d")

# --- Draw Border ---
border = turtle.Turtle()
border.speed(0)
border.pensize(4)
border.color("red")
border.penup()
border.goto(-310, 250)
border.pendown()
for _ in range(2):
    border.forward(620)
    border.right(90)
    border.forward(500)
    border.right(90)
border.hideturtle()

# --- Score ---
score = 0
delay = 0.1

# --- Snake Head ---
snake = turtle.Turtle()
snake.speed(0)
snake.shape("square")
snake.color("green")
snake.penup()
snake.goto(0, 0)
snake.direction = "stop"

# --- Food ---
fruit = turtle.Turtle()
fruit.speed(0)
fruit.shape("square")
fruit.color("blue")
fruit.penup()
fruit.goto(30, 30)

# Snake body segments
segments = []

# --- Score Display ---
scoring = turtle.Turtle()
scoring.speed(0)
scoring.color("white")
scoring.penup()
scoring.hideturtle()
scoring.goto(0, 300)
scoring.write("Score: 0", align="center", font=("Courier", 24, "bold"))

# --- Movement Functions ---
def go_up():
    if snake.direction != "down":
        snake.direction = "up"

def go_down():
    if snake.direction != "up":
        snake.direction = "down"

def go_left():
    if snake.direction != "right":
        snake.direction = "left"

def go_right():
    if snake.direction != "left":
        snake.direction = "right"

def move():
    if snake.direction == "up":
        snake.sety(snake.ycor() + 20)
    if snake.direction == "down":
        snake.sety(snake.ycor() - 20)
    if snake.direction == "left":
        snake.setx(snake.xcor() - 20)
    if snake.direction == "right":
        snake.setx(snake.xcor() + 20)

# --- Keyboard Controls ---
screen.listen()
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")

# --- Main Game Loop ---
while True:
    screen.update()

    # Collision with fruit
    if snake.distance(fruit) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-240, 240)
        fruit.goto(x, y)

        # Increase score
        score += 1
        scoring.clear()
        scoring.write(f"Score: {score}", align="center", font=("Courier", 24, "bold"))

        # Add new segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("blue")
        new_segment.penup()
        segments.append(new_segment)

        delay = max(0.02, delay - 0.001)

    # Move body segments
    for i in range(len(segments) - 1, 0, -1):
        segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())

    if segments:
        segments[0].goto(snake.xcor(), snake.ycor())

    move()

    # Border collision
    if (
        snake.xcor() > 290 or snake.xcor() < -310 or
        snake.ycor() > 250 or snake.ycor() < -250
    ):
        time.sleep(1)
        screen.clear()
        screen.bgcolor("turquoise")
        scoring.goto(0, 0)
        scoring.write(f"Game Over\nYour score is {score}", align="center",
                      font=("Courier", 30, "bold"))
        break

    # Self collision
    for segment in segments:
        if segment.distance(snake) < 20:
            time.sleep(1)
            screen.clear()
            screen.bgcolor("turquoise")
            scoring.goto(0, 0)
            scoring.write(f"Game Over\nYour score is {score}", align="center",
                          font=("Courier", 30, "bold"))
            break

    time.sleep(delay)