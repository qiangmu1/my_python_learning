import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook

# 创建测试数据Excel文件
wb = Workbook()
ws = wb.active
ws.title = "成绩表"

# 写入表头
ws.cell(row=1, column=1, value='姓名')
ws.cell(row=1, column=2, value='学号')
ws.cell(row=1, column=3, value='成绩')

# 写入测试数据
test_data = [
    ('张三', '1001', 95),
    ('李四', '1002', 88),
    ('王五', '1003', 92),
    ('赵六', '1004', 78),
    ('孙七', '1005', 85),
]

for i, (name, xuehao, score) in enumerate(test_data, start=2):
    ws.cell(row=i, column=1, value=name)
    ws.cell(row=i, column=2, value=xuehao)
    ws.cell(row=i, column=3, value=score)

# 保存文件
wb.save('测试数据_成绩.xlsx')
print("测试数据文件已创建: 测试数据_成绩.xlsx")
print("文件包含5条测试数据，表头为：姓名、学号、成绩")
