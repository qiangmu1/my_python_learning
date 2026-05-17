import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from openpyxl import workbook
from openpyxl.reader.excel import load_workbook
# 这里先创建一个表格
wb = workbook.Workbook()
sheet = wb.worksheets[0]

# 创建主窗口
my_windows = tk.Tk()
my_windows.title('成绩汇总和统计')
my_windows.geometry('650x500+200+200')

# 设置函数用以记录和删除数据
def remove():
    # 获取选中的项
    selected_indices = listbox.curselection()
    if not selected_indices:
        messagebox.showerror("错误", "请选择要删除的项")
        return
    
    # 从后往前删除，避免索引变化
    for index in reversed(selected_indices):
        listbox.delete(index)

def get():
    name = my_input1.get()
    temp = my_input2.get()
    # 增加列表的 key
    if not name.strip() and not temp.strip():
        messagebox.showerror('错误', "姓名和学号至少填写一项")
        return
    
    # 构建显示文本
    display_text = name
    if temp:
        if display_text:
            display_text = f"{name},{temp}"
        else:
            display_text = f",{temp}"
    
    listbox.insert(tk.END, display_text)
    my_input1.delete(0, tk.END)
    my_input2.delete(0, tk.END)

def end_result():
    items = listbox.get(0, tk.END)
    if not items:
        messagebox.showwarning("警告", "列表中没有数据")
        return
    
    # 确认对话框
    if not messagebox.askyesno("确认", f"确定要导出 {len(items)} 条数据到Excel吗？"):
        return
    
    t = 0
    for item in items:
        parts = item.split(',')
        name = parts[0] if len(parts) > 0 else ""
        xuehao = parts[1] if len(parts) > 1 else ""
        
        cell1 = sheet.cell(row=t + 1, column=1)
        cell2 = sheet.cell(row=t + 1, column=2)
        cell1.value = name
        cell2.value = xuehao
        t += 1
    
    wb.save('成绩汇总.xlsx')
    listbox.delete(0, tk.END)
    messagebox.showinfo("成功", f"已成功导出 {t} 条数据到 成绩汇总.xlsx")

def open_file():
    filename = filedialog.askopenfilename(defaultextension='.xlsx', title='选择Excel文件', filetypes=[('Excel文件', '*.xlsx'), ('所有文件', '*.*')])
    
    if not filename:
        return
    
    name_num = 0
    xuehao_num = 0
    scores_num = 0
    
    try:
        wb = load_workbook(filename)
        ws = wb.active
        name_code = []

        # 查找表头对应的列号
        for i in range(1, ws.max_column + 1):
            if ws.cell(row=1, column=i).value == '姓名':
                name_num = i
            elif ws.cell(row=1, column=i).value == '学号':
                xuehao_num = i
            elif ws.cell(row=1, column=i).value == '成绩':
                scores_num = i
        
        # 检查格式：至少要有姓名或学号之一
        if name_num == 0 and xuehao_num == 0:
            messagebox.showerror("错误", "Excel文件格式不正确！\n必须包含「姓名」或「学号」列之一")
            return
        
        # 成绩列不是必须的，可以没有（教师后续可以手动录入）
        # if scores_num == 0:
        #     messagebox.showerror("错误", "Excel文件格式不正确！\n必须包含「成绩」列")
        #     return
        
        # 读取数据：格式为 "姓名,学号,成绩"，没有的用空表示
        for i in range(2, ws.max_row + 1):
            # 只有当列号大于0时才读取，否则用空字符串
            name = ws.cell(row=i, column=name_num).value if name_num > 0 else ""
            xuehao = ws.cell(row=i, column=xuehao_num).value if xuehao_num > 0 else ""
            score = ws.cell(row=i, column=scores_num).value if scores_num > 0 else ""
            
            # 至少要有姓名或学号之一
            if name or xuehao:
                # 用逗号保留位置，即使没有某个字段也显示出来
                name_code.append(f"{name},{xuehao},{score}")
        
        # 添加到列表
        for item in name_code:
            listbox.insert(tk.END, item)
        
        messagebox.showinfo("成功", f"成功导入 {len(name_code)} 条数据！")
        
    except Exception as e:
        messagebox.showerror("错误", f"导入失败：{str(e)}")

# 创建顶部菜单栏
menubar = tk.Menu(my_windows)
my_windows.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="文件", menu=file_menu)
file_menu.add_command(label="导入", command=open_file)
file_menu.add_separator()
file_menu.add_command(label="退出", command=my_windows.quit)

# 创建主框架
main_frame = tk.Frame(my_windows, padx=30, pady=20)
main_frame.pack(fill=tk.BOTH, expand=True)

# 创建标题标签
title_label = tk.Label(main_frame, text='成绩汇总和统计系统', font=('黑体', 18, 'bold'), fg='#2c3e50')
title_label.grid(row=0, column=0, columnspan=4, pady=(0, 20))

# 创建输入框架
input_frame = tk.Frame(main_frame)
input_frame.grid(row=1, column=0, columnspan=4, pady=(0, 15), sticky='ew')

tk.Label(input_frame, text='姓名:', font=('宋体', 12)).grid(row=0, column=0, padx=5, pady=10)
my_input1 = tk.Entry(input_frame, width=15, font=('宋体', 12))
my_input1.grid(row=0, column=1, padx=5, pady=10)

tk.Label(input_frame, text='学号:', font=('宋体', 12)).grid(row=0, column=2, padx=5, pady=10)
my_input2 = tk.Entry(input_frame, width=15, font=('宋体', 12))
my_input2.grid(row=0, column=3, padx=5, pady=10)

# 创建按钮框架
button_frame = tk.Frame(main_frame)
button_frame.grid(row=2, column=0, columnspan=4, pady=(0, 15))

my_button = tk.Button(button_frame, text="添 加", command=get, width=12, font=('宋体', 11), bg='#3498db', fg='white', relief='flat')
my_button.pack(side=tk.LEFT, padx=8)

my_remove = tk.Button(button_frame, text="删 除", command=remove, width=12, font=('宋体', 11), bg='#e74c3c', fg='white', relief='flat')
my_remove.pack(side=tk.LEFT, padx=8)

end_result_btn = tk.Button(button_frame, text="导出到Excel", command=end_result, width=12, font=('宋体', 11), bg='#27ae60', fg='white', relief='flat')
end_result_btn.pack(side=tk.LEFT, padx=8)

# 创建列表框架（带滑块）
list_frame = tk.Frame(main_frame)
list_frame.grid(row=3, column=0, columnspan=4, sticky='nsew')

main_frame.grid_rowconfigure(3, weight=1)
main_frame.grid_columnconfigure(0, weight=1)

# 创建列表框（替代Combobox）
scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
listbox = tk.Listbox(list_frame, width=60, height=15, font=('宋体', 11), yscrollcommand=scrollbar.set, selectmode=tk.EXTENDED)
scrollbar.config(command=listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=5)

my_windows.mainloop()
