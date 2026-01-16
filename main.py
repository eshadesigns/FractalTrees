from turtle import *

# setup
tracer(0, 0) # skips over animation --> comment out this line to visualize the process
bgcolor("black")
pencolor("green")
hideturtle()

# start position
penup()
goto(0, -300)
pendown()
left(90) # Point up

def drawTree(len, dl, deg):

    # base case
    if len < 8:
        return

    forward(len)

    # right branch
    right(deg)
    drawTree(len * dl, dl, deg)
    left(deg)

    # left branch
    left(deg)
    drawTree(len*dl, dl, deg)
    right(deg)

    # turtle returns to previous position
    backward(len)

# main code
drawTree(200, 0.75, 30)

# refresh and exit condition
update()
exitonclick()
