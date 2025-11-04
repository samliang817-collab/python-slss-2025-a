import turtle

# Setup
wn = turtle.Screen()
t = turtle.Turtle()
t.speed(5)

t.pencolor("green")
t.pensize(10)


def draw_house(size):
    """Draws a simple house recursively."""
    if size < 200:
        t.fillcolor("blue")
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.fillcolor("yellow")
    t.begin_fill()
    t.left(90)
    t.right(30)
    for _ in range(3):
        t.forward(size)
        t.right(120)
    t.end_fill()
    t.penup()
    t.left(45)
    t.forward(size / 1.4)
    t.right(90)
    t.forward(size / 1.4)
    t.left(45)

    t.penup()
    t.forward(size / 1.3)
    t.left(90)
    t.forward(size)
    t.right(90)
    t.pendown()

    draw_house(size / 1.2)

    t.penup()
    t.right(90)
    t.backward(size)
    t.left(90)
    t.backward(size / 1.1)
    t.pendown()


draw_house(150)


# Finish
wn.exitonclick()
