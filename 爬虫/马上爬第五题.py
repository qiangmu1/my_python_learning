import json
import time
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests

def encrypt_xl(page_number: int) -> str:
    """
    生成与前端 loadPage 相同的 xl 加密字符串
    :param page_number: 页码
    :return: 十六进制加密字符串
    """
    # 固定密钥和 IV（与 JS 一致）
    key = b'jo8j9wGw%6HbxfFn'      # 16 字节 AES-128
    iv = b'0123456789ABCDEF'       # 16 字节

    # 构造参数对象
    timestamp = int(time.time() * 1000)   # 毫秒时间戳
    params = {
        "page": page_number,
        "_ts": timestamp
    }
    json_str = json.dumps(params, separators=(',', ':'))  # 紧凑 JSON，无空格
    data = json_str.encode('utf-8')

    # AES-CBC 加密
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(data, AES.block_size))

    # 返回十六进制字符串
    return encrypted.hex()


headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "cache-control": "no-cache",
    "content-type": "application/json",
    "origin": "https://mashangpa.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://mashangpa.com/problem-detail/5/",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0"
}
cookies = {
    "Hm_lvt_0d2227abf9548feda3b9cb6fddee26c0": "1775456127",
    "HMACCOUNT": "23B4CB3C8FA2F69C",
    "sessionid": "sop02bsk5i7v4q9aq7vmae9rpdhdzw5g",
    "Hm_lpvt_0d2227abf9548feda3b9cb6fddee26c0": "1775478771"
}
url = "https://mashangpa.com/api/problem-detail/5/data/"
total=0
for i in range(1,21):
    xl = encrypt_xl(i)
    data = {
        "xl": xl
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, cookies=cookies, data=data)
    if response.ok:
        total+= sum(response.json()['current_array'])
print(total)