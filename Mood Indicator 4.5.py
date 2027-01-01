import turtle

screen = turtle.Screen()
user = turtle.Turtle()
user.speed(-10)

question = input("Whats ya mood?") 

if question ==  "happy" or question == "Happy" or question == "HAPPY" : 
  user.begin_fill()
  for i in range(36):
    user.forward(20)
    user.left(10) 
  user.end_fill()
  
  user.penup()
  user.goto(-50, 140)
  user.pendown()
  
  user.begin_fill()
  user.color("red")
  for i in range(117):
    user.forward(1)
    user.left(3)
  user.end_fill()
  
  user.penup()
  user.goto(50, 140)
  user.pendown()
  
  user.begin_fill()
  user.color("yellow")
  for i in range(115):
    user.forward(1)
    user.left(3)
  user.end_fill()
  
  user.penup()
  user.goto(-78, 100)
  user.pendown()
  user.setheading(270)
  
  user.begin_fill()
  user.color("blue")
  for i in range(17):
    user.forward(17)
    user.left(12)
  user.end_fill()
  
  
  
if question ==  "ok" or question == "Ok" or question == "OK" : 
  user.begin_fill()
  for i in range(36):
    user.forward(20)
    user.left(10) 
  user.end_fill()

  user.penup()
  user.goto(-50, 140)
  user.pendown()
  
  user.begin_fill()
  user.color("yellow")
  for i in range(117):
    user.forward(1)
    user.left(3)
  user.end_fill()
  
  user.penup()
  user.goto(50, 140)
  user.pendown()
  
  user.begin_fill()
  user.color("yellow")
  for i in range(115):
    user.forward(1)
    user.left(3)
  user.end_fill()
  
  user.penup()
  user.goto(-50, 85)
  user.pendown()
  
  user.left(25)
  user.forward(100)
  
