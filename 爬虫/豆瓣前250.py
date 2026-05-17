import pandas as pd
import requests
from bs4 import BeautifulSoup
movie_250=[]
for i in range(0,250,25):
    url=f'''https://movie.douban.com/top250?start={i}filter='''
    response =requests.get(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0"})
    if response.ok:
        h = BeautifulSoup(response.text, 'html.parser')
        t=h.find_all('div',{'class':'info'})
        i1=1
        for h1 in t:
            name=h1.find('span',{'class':'title'}).text.strip()
            name1=h1.find('div',{'class':'bd'}).text.replace("\n",'')


            name2=h1.find('span',{'class':'rating_num'}).text
            name3=h1.find("p",{'class':'quote'}).text.replace("\n",'')


            movie_dict={
                '序号':i1+i,
                '电影名称':name,
                '简介':name3,
                '演员情况':name1,
                '评分':name2
            }
            movie_250.append(movie_dict)
            i1 += 1
            print("{}获取成功".format(i1))
df=pd.DataFrame(movie_250)
df.to_excel("C:/Users/29787/Desktop/豆瓣前250名电影.xlsx",index=False)
print('dayingchenggong')


