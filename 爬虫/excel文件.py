import random

from openpyxl import*
wb=load_workbook('体温表.xlsx')
sheet=wb.worksheets[0]
sheet.sheet_properties.tabColor='0080FF'
for i in range(1,100):
    cell=sheet.cell(row=i,column=2)
    cell.value=i
    sheet.cell(row=i,column=3).value=round(random.uniform(36,37),2)
wb.save("体温表.xlsx")
