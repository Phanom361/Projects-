import random
import turtle

screen = turtle.Screen()
pen = turtle.Turtle()
pen.speed(0)

brick_width = 50
brick_height = 25
mortar = 4

brick_colors = ["#8B3A3A", "#A52A2A", "#B22222", "#9E473B", "#7A2E2E", "#B85D43"]

start_x = -250
start_y = 150

def draw_brick(x, y, width, height, color):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()

    for i in range(2):
        pen.forward(width)
        pen.right(90)
        pen.forward(height)
        pen.right(90)
    pen.end_fill()
    
x = start_x
y = start_y

for row in range(10):
    for col in range(9):
        color = random.choice(brick_colors)
        draw_brick(x, y, brick_width, brick_height, color)
        x = x + brick_width + mortar

    x = start_x
    y = y - brick_height - mortar
