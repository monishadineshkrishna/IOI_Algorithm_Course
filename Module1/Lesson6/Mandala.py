import turtle
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Neon Mandala")

pen = turtle.Turtle()
pen.speed("fastest")
pen.hideturtle()

colors = ["red", "orange", "yellow",
         "lime", "cyan", "violet",
         "pink", "white"]

for i in range(80):
    pen.color(colors[i % len(colors)])
    pen.width(2)
    pen.forward(i*2)
    pen.right(91)

pen.penup()
pen.goto(0,-60)
pen.setheading(90)
pen.down()
pen.color("gold","yellow")
pen.begin_fill()
for i in range(5):
    pen.forward(130)
    pen.right(144)
pen.end_fill()

pen.penup()
pen.goto(0, 0)
pen.pendown()
petal_colors = ["cyan", "lime", "violet", "orange", "deeppink"]
for i in range(36):
    pen.color(petal_colors[i % len(petal_colors)],
                petal_colors[(i + 2) % len(petal_colors)])
    pen.begin_fill()
    for j in range(4):
        pen.forward(55)
        pen.right(90)
    pen.end_fill()
    pen.right(10)

# KEEP WINDOW OPEN
turtle.done()