import turtle
import math
screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)
pen.color("#ff3366")

text = "I LOVE YOU "

for scale in range (10 , 17):
    for i in range(100):
        t = i * 2 * math.pi / 100
        x = 16 * math.sin(t) ** 3 
        y = (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))

        pen.goto(x * scale, y *scale)
        pen.write(text , align = "center" , font=("Arial",8 , "bold"))

turtle.done()