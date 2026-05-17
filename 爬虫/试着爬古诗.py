
import requests as re
from urllib.parse import urljoin
import os

from bs4 import BeautifulSoup
path="C:/Users/29787/Desktop/诗经"
if not os.path.exists(path):
    os.mkdir(path)
t='https://www.gushiwen.cn/gushi/shijing.aspx'
context=re.get(t)
if context.ok:

    h=BeautifulSoup(context.text,'html.parser')
    all_span=h.find_all('span')
    t=1
    for span1 in all_span:
        all_a=span1.find_all('a')
        for a1 in all_a:
            re1 = a1.get('href')
            re2=urljoin('https://www.gushiwen.cn',re1)
            re2=re.get(re2)


            if re2.ok and t<300:
                h = BeautifulSoup(re2.text, 'html.parser')
                h1 = h.find('div', attrs={'class': 'contson'})
                h2 = h1.text.strip()
                with open(f'''C:/Users/29787/Desktop/诗经/文件{t}.txt''','w',encoding='utf-8') as f:
                    f.write(f'''{h2}''')
                t=t+1
                    
                 




