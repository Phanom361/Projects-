import turtle
project = turtle.Turtle()

project.penup()
project.goto(-100,-100)
project.pendown()

project.begin_fill()

project.color("red")

for i in range(1000):

	project.forward(1)
	project.left(1)
project.color("blue")

project.end_fill()
