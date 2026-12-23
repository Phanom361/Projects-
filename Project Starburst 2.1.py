import turtle
t = turtle.Turtle()

def draw_circle(circle_size, circle_color):
  t.color(circle_color)
  t.begin_fill()
  for i in range(36):
    t.forward(circle_size)
    t.left(10)
    
  t.end_fill()

draw_circle(10, "red")

t.penup()
t.goto(0,50)
t.goto(100,100)
t.pendown()
draw_circle(5, "yellow")

t.penup()
t.goto(0,50)
t.goto(-100,-42.7)
t.pendown()
draw_circle(5, "blue")

