import time
import random
import turtle


class Board:
    def __init__(self):
        self.wn = turtle.Screen()
        self.pen = turtle.Turtle()
        self.pen.speed(0)
        self.pen.color("white")
        self.pen.shape("square")
        self.pen.penup()
        self.pen.hideturtle()

    def show_board(self):
        self.wn.title("Snake Game")
        self.wn.bgcolor("black")
        self.wn.setup(
            width=600,
            height=600,
        )
        self.wn.tracer(0)
        self.wn.cv._rootwindow.resizable(False, False)

    def show_score(self, score, high_score):
        self.pen.clear()
        self.pen.goto(0, 250)
        self.pen.write(
            f"Score: {score}  High Score: {high_score}",
            align="center",
            font=("Courier", 24, "normal"),
        )


class Snake:
    def __init__(self):
        self.head = turtle.Turtle()
        self.segments = []

    def body(self):
        self.head.speed(0)
        self.head.penup()
        self.head.goto(0, 0)
        self.head.shape("square")
        self.head.color("white")
        self.head.direction = "stop"

    def grow(self):
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("white")
        new_segment.penup()
        if self.segments:
            last_segment = self.segments[-1]
            new_segment.goto(last_segment.xcor(), last_segment.ycor())
        else:
            new_segment.goto(self.head.xcor(), self.head.ycor())
        self.segments.append(new_segment)


class Movement:
    def __init__(self, board, snake):
        self.board = board
        self.snake = snake

    def go_up(self):
        if self.snake.head.direction != "down":
            self.snake.head.direction = "up"

    def go_down(self):
        if self.snake.head.direction != "up":
            self.snake.head.direction = "down"

    def go_right(self):
        if self.snake.head.direction != "left":
            self.snake.head.direction = "right"

    def go_left(self):
        if self.snake.head.direction != "right":
            self.snake.head.direction = "left"

    def move(self):
        if self.snake.head.direction == "up":
            y = self.snake.head.ycor()
            self.snake.head.sety(y + 20)

        if self.snake.head.direction == "down":
            y = self.snake.head.ycor()
            self.snake.head.sety(y - 20)

        if self.snake.head.direction == "right":
            x = self.snake.head.xcor()
            self.snake.head.setx(x + 20)

        if self.snake.head.direction == "left":
            x = self.snake.head.xcor()
            self.snake.head.setx(x - 20)

    def keys(self):
        self.board.wn.listen()
        self.board.wn.onkeypress(self.go_up, "w")
        self.board.wn.onkeypress(self.go_down, "s")
        self.board.wn.onkeypress(self.go_left, "a")
        self.board.wn.onkeypress(self.go_right, "d")

    def seg_move(self):
        for i in range(len(self.snake.segments) - 1, 0, -1):
            x = self.snake.segments[i - 1].xcor()
            y = self.snake.segments[i - 1].ycor()
            self.snake.segments[i].goto(x, y)
            if len(self.snake.segments) > 0:
                x = self.snake.head.xcor()
                y = self.snake.head.ycor()

                self.snake.segments[0].goto(x, y)


class Food:
    def __init__(self):
        self.food = turtle.Turtle()
        colors = random.choice(["red", "green"])
        shape = random.choice(["square", "circle"])
        self.food.shape(shape)
        self.food.color(colors)
        self.food.penup()
        self.food.speed(0)
        self.food.goto(0, 100)

    def show_food(self):
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        self.food.goto(x, y)


class Game:
    def __init__(self):
        self.board = Board()
        self.snake = Snake()
        self.movement = Movement(self.board, self.snake)
        self.food = Food()
        self.score = 0
        self.high_score = 0
        self.delay = 0.1

    def collision(self):
        if (
            self.snake.head.xcor() > 290
            or self.snake.head.xcor() < -290
            or self.snake.head.ycor() > 290
            or self.snake.head.ycor() < -290
        ):
            time.sleep(1)
            self.snake.body()
            self.food.show_food()
            self.board.pen.write(
                "Game Over", align="center", font=("Courier", 24, "normal")
            )
            self.score = 0
            self.board.show_score(self.score, self.high_score)
            for segment in self.snake.segments:
                segment.goto(1000, 1000)
            self.snake.segments.clear()
        for segment in self.snake.segments:
            if segment.distance(self.snake.head) < 20:
                time.sleep(1)
                self.snake.body()
                self.food.show_food()
                self.board.pen.goto(0, 0)
                self.board.pen.write(
                    "Game Over", align="center", font=("Courier", 24, "normal")
                )
                time.sleep(2)
                self.board.pen.clear()
                self.score = 0
                self.delay = 0.1
                self.board.show_score(self.score, self.high_score)
        if self.snake.head.distance(self.food.food) < 20:
            self.food.show_food()
            self.snake.grow()
            self.score += 10
            self.delay -= 0.001
            if self.score > self.high_score:
                self.high_score = self.score
            self.board.show_score(self.score, self.high_score)

    def start(self):
        self.board.show_board()
        self.snake.body()
        self.movement.keys()
        self.food.show_food()
        self.board.show_score(self.score, self.high_score)

        while True:
            self.movement.seg_move()
            self.movement.move()
            self.board.wn.update()
            time.sleep(self.delay)
            self.collision()


Game().start()
