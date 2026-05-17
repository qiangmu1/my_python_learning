import turtle as t

t.bgcolor("black")
sides=6
colors=["red","blue","while","pink","green","purple"]
t.speed(3)
for x in range(100):
    t.pencolor(colors[(2*x+1)%sides])
    t.write("i love you")
    t.penup()
    t.forward(x*6/sides+2)
    t.pendown()
    t.left(180/sides+1)
    t.width(x*2)
