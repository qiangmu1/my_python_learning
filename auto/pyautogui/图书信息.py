import threading
from openpyxl import workbook
import requests
from lxml import etree
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
sem=threading.Semaphore(5)
Lock=threading.Lock()
wb=workbook.Workbook()
sheet=wb.create_sheet('图书信息',0)
#要经过几次循环
#URLhttps://book.douban.com/top250?start=225
#for i in range(0,250,25):
def seek(i):
    with sem:
        url=f'https://book.douban.com/top250?start={i}'
        #准备请求头
        response=requests.get(url,headers=headers)
        if response.ok:
            print(f"第{i//25+1}页数据已经爬取")
            #每一页中大概有25个单位逐一排布使用xpath
            result=response.text
            result=etree.HTML(result)
            for j in range(25):
                #表格中第几个index
                index=i+j+1
                name = result.xpath('//div[@class="pl2"]/a/@title')[j]
                profile = result.xpath('//p[@class="pl"]/text()')[j]
                with Lock:
                    cell1=sheet.cell(index,1)
                    cell2 = sheet.cell(index, 2)
                    cell1.value=name
                    cell2.value=profile
        else:
            print("爬取失败")

thread=[]
for i in range(0,250,25):
    t=threading.Thread(target=seek,args=(i,))
    t.start()
    thread.append(t)

for i in thread:
    i.join(timeout=10)

wb.save("C:/Users/29787/Desktop/图书.xlsx")