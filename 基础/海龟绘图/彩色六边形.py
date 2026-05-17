import turtle as t
t.bgcolor("black")
sides=6
t.speed(10)
t.width(22)
color=['red','yellow','green','blue','orange','purple']
for x in range(360):
    t.pencolor(color[x%sides])
    t.forward(x*3/sides+x)
    t.left(360/sides+1)
    t.width(x*sides/200)