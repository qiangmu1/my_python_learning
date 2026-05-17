import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests
import hashlib
s = hashlib.md5(f"sssssbbbbb{tt}".encode()).hexdigest()
import time
tt = int(time.time() * 1000)
headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://mashangpa.com/problem-detail/6/",
    "s": "f8059a02b7ab92146b6006e498ddecc5",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "tt": "1775480919022",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0"
}
cookies = {
    "Hm_lvt_0d2227abf9548feda3b9cb6fddee26c0": "1775456127",
    "HMACCOUNT": "23B4CB3C8FA2F69C",
    "sessionid": "sop02bsk5i7v4q9aq7vmae9rpdhdzw5g",
    "Hm_lpvt_0d2227abf9548feda3b9cb6fddee26c0": "1775480919"
}
total=0
url = "https://mashangpa.com/api/problem-detail/6/data/"
for i in range(1,21):
    params = {
        "page": f"{i}"
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    if response.ok:
        print(f"第{i}页爬取成功")
        data = response.json()
        total=sum(data[current_array])

print(response.text)
print(response)