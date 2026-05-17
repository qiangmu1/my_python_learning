import requests
import re,time,hashlib
cookies = {
    "Hm_lvt_0d2227abf9548feda3b9cb6fddee26c0": "1775282797",
    "HMACCOUNT": "2624F22FB22CA936",
    "sessionid": "am6u86hmic3172v98y9ytgolpmdp42nj",
    "Hm_lpvt_0d2227abf9548feda3b9cb6fddee26c0": "1775284896",
}

# 完整的 headers（从你发的复制）
headers = {
    "accept": "*/*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://mashangpa.com/problem-detail/2/",
    "sec-ch-ua": '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
}
def generate_sign(page_number):
    timestamp = int(time.time() * 1000)
    sign_str = f"tuling{timestamp}{page_number}"
    sign = hashlib.md5(sign_str.encode()).hexdigest()
    return sign, timestamp
total=0
for i in range(1,21):
    sign, timestamp = generate_sign(i)
    url = f"https://mashangpa.com/api/problem-detail/4/data/?page={i}&sign={sign}&_ts={timestamp}"
    resp = requests.get(url, headers=headers, cookies=cookies)
    if resp.ok:
        print(f"第{i}爬取成功,result如下:")
        print(resp.json()['current_array'])
        total += sum(resp.json()['current_array'])
print(total)