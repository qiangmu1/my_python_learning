import tkinter as tk
mywin = tk.Tk()
mywin.title("button")
mywin.geometry("300x300")
mywin.resizable(True,False)
def button_click():
    if mylabel.cget('text') == 'button on':
        print("button on")
        mylabel.config(text="button  off",fg='blue',bg='pink',font=('Arial',15))
    else:
        print("button off")
        mylabel.config(text="button on",fg='red',bg='yellow',font=('Verdana',15))
mylabel = tk.Button(mywin,text="button on",fg='red',bg='yellow',font=('Verdana',15),width=10,height=2,command=button_click)
mylabel.pack()
mywin.mainloop()