import random
import time

from lxml import etree
from bs4 import BeautifulSoup
from openpyxl import*
from requests import *
keyword=input("请输入关键字")
url=f'https://search.bilibili.com/all?keyword={keyword}'
responses =  get(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0"})
if responses.ok:
    print("成功获得结果")
    tree=etree.HTML(responses.text)
    for video_card in tree.xpath('//div[@class="bili-video-card"]//@href')[0::3]:
         URL1=video_card.replace('//','')
         response2=get(URL1,headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0"})
         if response2.ok:
             print(response2.json())



