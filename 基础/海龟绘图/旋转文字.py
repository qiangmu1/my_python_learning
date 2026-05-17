import turtle
turtle.color(),
turtle.screensize(800,600,'black')
turtle.begin_fill()
turtle.speed(10)
stuname=turtle.textinput("起输入学生姓名","学生姓名")
mycolor=["green","red","pink","yellow"]
for x in range(80):
    turtle.pencolor(mycolor[x%4])
    turtle.penup()
    turtle.forward(x*4)
    turtle.down()
    turtle.write(stuname,font=("Arial",int((x+4)/4),"bold"))
    turtle.left(93)

