import tkinter as tk
import entry输入文本控件
from GUI.entry输入文本控件 import*

def remove():
    my_listbox.delete("active")
def inputword():
    my_listbox.insert(tk.END, inputword1.get())
    inputword1.delete(0, tk.END)
    my_listbox.insert(tk.END,inputword2.get())
    inputword2.delete(0, tk.END)
mywin=initialize('电话簿应用',"240x400+50+50")
my_listbox=tk.Listbox(mywin)
mylab=initialize_label(text='你可以添加人员和电话')
mylab1=initialize_label("姓名")
mylab2=initialize_label('电话')
inputword1=initialize_entry()
inputword2=initialize_entry()
button=initialize_button('确定',command=inputword)
buttton1=initialize_button('删除',command=remove)
mylab.pack()
my_listbox.pack()
mylab1.pack()
inputword1.pack()
mylab2.pack()
inputword2.pack()
button.pack()
buttton1.pack()
mywin.mainloop()