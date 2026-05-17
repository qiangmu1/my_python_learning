import tkinter as tk

mywindows = tk.Tk()
mywindows.title("小球")

# 画布大小
WIDTH = 500
HEIGHT = 500

# 小球初始位置和速度
x, y = 100, 50
x_speed = 2
y_speed = 2

# 创建画布
my_canvas = tk.Canvas(mywindows, width=WIDTH, height=HEIGHT, bg="black")
my_canvas.pack()

# 创建小球（使用圆形而不是矩形）
my_ball = my_canvas.create_oval(x-20, y-20, x+20, y+20, 
                               outline="red", 
                               fill='yellow', 
                               width=6)

def move():
    global x, y, x_speed, y_speed
    
    # 更新位置
    x += x_speed
    y += y_speed
    
    # 边界检测和反弹
    if x <= 20 or x >= WIDTH - 20:
        x_speed = -x_speed
    if y <= 20 or y >= HEIGHT - 20:
        y_speed = -y_speed
    
    # 移动小球
    my_canvas.coords(my_ball, x-20, y-20, x+20, y+20)
    
    # 递归调用，创建动画效果
    mywindows.after(10, move)

# 启动动画
move()

# 启动主循环
mywindows.mainloop()