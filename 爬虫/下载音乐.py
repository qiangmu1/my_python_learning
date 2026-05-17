import requests
import urllib.parse

# ========== 用户输入 ==========
keyword = input("请输入要搜索的歌曲名: ")

# ========== 自动编码 ==========
encoded_keyword = urllib.parse.quote(keyword)

# ========== 请求参数 ==========
headers = {
    "accept": "text/javascript, application/javascript, application/ecmascript, application/x-ecmascript, */*; q=0.01",
    "accept-language": "zh-CN,zh;q=0.9",
    "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
    "origin": "https://music.gdstudio.org",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "x-requested-with": "XMLHttpRequest"
}
# 直接用你工具转出来的 cookie，不要动
cookies = {
    "cf_clearance": "tnfa9bnf6kuJTtYinZ45ezjDvNV_yorCtQFnOPf8pBA-1775556424-1.2.1.1-EG0gfsNzMjn3fVBs2AIt9onBoN7IcQXqeMCorb.vJNGMyFfBHtGEn2u22fUUaBhHXi1jyWNzcnF0WA0WBWaQEaJNlXCQz0GUvtBnOAwKexY.YCMVsZTXjAz62ck91cJ3Fffv7BLCLBBW1UIy.CrsG1kw7OzzQSJjBuKBYgMqC868KQI0XA_tVYTX92ixDPNsAtpYA.QmxFkb3hz7lk6Sd1zjKIokZozN2i4nNbZzOgr_SGywkj4MNXWH.PA_HkqIh4m_Gv.7I1D0fLJlQqzUL3oFYFLsf84F9k.eUJsgs7ioFA4MPYCfu5DyfbGBXWTmD12N58EXUJzBFYqVws7ILw"
}

url = "https://music.gdstudio.org/api.php"
params = {
    "callback": "test123"
}
data = {
    "types": "search",
    "count": "20",
    "source": "netease",
    "pages": "1",
    "name": encoded_keyword,  # ← 用户输入的关键词
    "s": "975C0423"
}

# ========== 发送请求 ==========
response = requests.post(url, headers=headers, cookies=cookies, params=params, data=data)

print("状态码:", response.status_code)
print("返回内容:", response.text)