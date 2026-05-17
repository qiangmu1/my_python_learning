import random
from openpyxl import*
wb=workbook.Workbook()
sheet=wb.worksheets[0]
for i in range(1,8):
    sum=0
    for j in range(1,3):
        cell=sheet.cell(i,j)
        cell.value=input(f"请输入第{i}行第{j}列的数据")
        sum+=int(cell.value)
    cell1=sheet.cell(i,3)
    cell1.value=sum
wb.save("偶.xlsx")
