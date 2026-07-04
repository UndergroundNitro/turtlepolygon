import turtle
screen = turtle.Screen()
screen.bgcolor("orange")
screen.title("Turtle Check")
screen.setup(width=600, height=600)
turtle.pencolor("darkblue")
sides = 6
length = 70
angle = 360 / sides
for i in range(sides):
    turtle.forward(length)
    turtle.right(angle)