import turtle
turtle.color("red")
turtle.speed(0)
turtle.pensize(5)
# negyzet
i=0
while i < 4:
    turtle.forward(100)
    turtle.right(90)
    i+=1
# haromszog
turtle.left(45)
turtle.forward(71)
turtle.right(90)
turtle.forward(71)
turtle.setheading(0)
turtle.goto(0,0)

turtle.done()