import tkinter as tk
import time
def initialize(title="entry",geometry="300x300+0+0"):
    global my_windows
    my_windows=tk.Tk()
    my_windows.title(title)
    my_windows.geometry(geometry)
    return my_windows
def initialize_label(text,width=20,height=1):
    my_label=tk.Label(my_windows,text=text,width=width,height=height,font=("Arial",14))
    return my_label
def initialize_button(text,command):
    my_button=tk.Button(my_windows,text=text,command=command)
    return my_button
def initialize_entry():
    my_entry=tk.Entry(my_windows,width=20)
    return my_entry
#设置常数a决定输入的是姓名温度
a=1
def get_info():
    global a
    match a:
        case 1:
            while 1:
                text=my_text.get().strip()
                if  not text:
                    my_label.config(text="输入不能为空,请重新输入")
                    continue
                else :
                    a+=1
                    my_label.config(text="请输入学号")
                    my_text.delete(0,tk.END)
                    return text
        case 2:
            while 1:
                text = my_text.get().strip()
                if not text:
                    my_label.config(text="输入不能为空,请重新输入")
                    continue
                else:
                    a+=1
                    my_text.delete(0, tk.END)
                    my_label.config(text="请输入温度")
                    return text
        case 3:
            while 1:
                text = my_text.get().strip()
                if not text:
                    my_label.config(text="输入不能为空,请重新输入")
                    continue
                else:
                    a=1
                    my_label.config(text="你已经输入完全,3秒后自动关闭程序")
                    time.sleep(3)
                    my_windows.destroy()
                    return text
    return None

if "__name__"=="__main__":
    my_windows=initialize("entry")
    my_text=initialize_entry()
    my_label=initialize_label("请输入你的名字:")
    my_button=initialize_button(text="确定",command=get_info)
    my_text.pack()
    my_label.pack()
    my_button.pack()

    def check():
        print(my_text.get())
    my_windows.mainloop()