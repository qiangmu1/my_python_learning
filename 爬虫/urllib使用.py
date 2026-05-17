import urllib.request
import urllib.parse
#https://fanyi.baidu.com/sug
url='https://fanyi.baidu.com/sug'
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0"}
data={
    'kw':'我的'
}
data=urllib.parse.urlencode(data).encode('utf-8')
request=urllib.request.Request(url=url,data=data,headers=headers)
response=urllib.request.urlopen(request)
reply=response.read().decode("utf_8")
import json
obj=json.loads(reply)
print(obj)

