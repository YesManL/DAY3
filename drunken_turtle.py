import turtle
import random

turtle.shape('circle')
while (True):
    turtle.setheading(random.randint(-10, 10))
    turtle.forward(random.randint(100, 200))
    turtle.stamp()