import requests,urllib
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

url='https://www.xiaohongshu.com/user/profile/61eb64c5000000001000ad77?tab=liked&subTab=note'
data=requests.get(url,headers=headers)
with open("exam.html",'wb') as f:
    f.write(data.content)