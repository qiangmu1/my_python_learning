import tkinter as tk
from openpyxl import workbook
from openpyxl.reader.excel import load_workbook

from  entry输入文本控件 import*
from tkinter import ttk,messagebox
from tkinter import filedialog
#这里先创建一个表格
wb = workbook.Workbook()
sheet=wb.worksheets[0]
my_windows=initialize('体温表输入','500x500+200+200')
mylab1=initialize_label('请输入您的体温表')

#设置函数用以记录和删除数据
def remove():
    num=my_listbook.current()
    list1=list(my_listbook['value'])
    if 0 <= num < len(list1):
        list1.remove(list1[num])
        my_listbook['value']=list1

    else:
        messagebox.showerror("错误", "请选择要删除的项")

def get():
    name=my_input1.get()
    temp=my_input2.get()
    #增加列表的key
    if name in my_listbook.keys():
        messagebox.showerror("错误","人员已存在请重新输入")
        my_input1.delete(0,tk.END)
        #如果没输入就报错
    elif not name.strip():
        messagebox.showerror('错误',"不能为空")
    elif not temp.strip():
        messagebox.showerror('错误',"不能为空")
    else:
        my_listbook["values"]=list(my_listbook['value'])+[f"{name}:{temp}度"]
        my_input1.delete(0,tk.END)
        my_input2.delete(0,tk.END)
        my_listbook.current(len(my_listbook['values'])-1)

def end_result():
    t=0
    for i in my_listbook['values']:
        cell1=sheet.cell(row=t+1,column=1)
        cell2=sheet.cell(row=t+1,column=2)
        list1=i.split(':')
        cell1.value=list1[0]
        cell2.value=list1[1]
        t+=1
    wb.save('体温表.xlsx')
    my_listbook.delete(0,tk.END)
    my_windows.destroy()
def open_file():
    #打开资源管理器
    filename=filedialog.askopenfilename(defaultextension='.xlsx')
    # 使用一个整数记录姓名,学号，成绩号
    name_num=0
    xuehao_num=0
    scores_num = 0

    if filename=="":
        filename=None
    else :
        wb=load_workbook(filename)
        ws=wb.active
        #使用元组储存姓名学号等信息
        global name_code=[]
        for i in range(1,ws.max_row+1):
            if ws.cell(row=1,column=i).value=='姓名':
                name_num=i
                continue
            elif ws.cell(row=1,column=i).value=='学号':
                xuehao_num=i
                continue
            elif ws.cell(row=1,column=i).value=='成绩':
                scores_num=i
        for i in ws.rows:
            name_code.append(f"{ws.cell(row=i,column=name_num).value},{ws.cell(row=xuehao_num).value},{ws.cell(row=i,column=scores_num).value}")
            name


#设置输入框

my_name=initialize_label('姓名')
my_temp=initialize_label('学号')
my_input1=initialize_entry()
my_input2=initialize_entry()
my_listbook=ttk.Combobox(my_windows)
my_listbook["values"] = []
my_button=initialize_button("确定",command=get)
my_remove=initialize_button('删除',command=remove)
end_result=initialize_button("全部录入",command=end_result)
my_daoru=initialize_button("导入",command=open_file)

#部署控件
my_listbook.grid(row=0, column=0,sticky='nsew')
mylab1.grid(row=1, column=0, columnspan=2)  # 使用 grid 替换原来的 pack
my_name.grid(row=1, column=0)  # 使用 grid 替换原来的 pack
my_input1.grid(row=1, column=1)
my_temp.grid(row=2, column=0)
my_input2.grid(row=2, column=1)
my_button.grid(row=3, column=0, columnspan=2)  # 按钮横跨两列
end_result.grid(row=3, column=1, columnspan=2)  # 同上
my_remove.grid(row=3, column=2,columnspan=2)
my_windows.mainloop()



