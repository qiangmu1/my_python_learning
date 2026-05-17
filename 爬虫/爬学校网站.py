import os
import requests
path="C:/Users/29787/Desktop/作业1"
for i in range(800,900):
    path1=path+f'/{i}.pdf'
    url=f'http://47.92.139.74/xdoj-ssm/problem/downloadTextFile.do?problemId={i}'
    re=requests.get(url,cookies={'JSESSIONID':'F0E7A5644C371074EC316D276A91C856','preferred_lang':'zh_CN'})
    if re.status_code==200 :
        with open(path1,'ab+') as f:
            f.write(re.content)
for file in os.scandir(path):
    if file.stat().st_size==0:
        os.remove(file.path)
