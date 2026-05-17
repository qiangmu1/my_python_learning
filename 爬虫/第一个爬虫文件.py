from email.quoprimime import header_encode
from idlelib.rpc import response_queue

import requests
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    "Referer": "目标网站的首页URL",  # 比如爬详情页时，Referer填首页
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9"
}
response= requests.get("https://www.mhua5.com/index.php/search?key=%E7%8C%AB%E4%B9%8B%E8%8C%97",headers)
print(response.text)