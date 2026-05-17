import requests
import bs4

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
data={'types':'search',
'count':'20',
'source':'netease',
'pages':'1',
'name':'qq',
's':'E2EB7FB7'}
re=requests.get('https://music.gdstudio.org/api.php?callback=jQuery111301845322882792425_1767099982365',data=data,headers=headers)
print(re)