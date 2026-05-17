import requests
import os

tip = '''184
186
187
192
196
212
227
230
231
232
238
248
249
253
262
263
264
276
277
283
284
286
289
290
292
293'''

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Cache-Control": "max-age=0",
    "Connection": "keep-alive",
    "Referer": "https://cvnis.xidian.edu.cn/xdoj-ssm/team/submit.do",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "sec-ch-ua": '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

cookies = {
    "JSESSIONID": "253114014EDE3A2A4821F2B246B2DCCD",
    "cvnis_zhjy_auth": "D68F3269B46D9FCBD3E02C0C72476247",
    "D68F3269B46D9FCBD3E02C0C72476247": "25039100545",
    "nav_ctId": "67",
    "nav_courseId": "16",
    "67": "67",
    "UqZBpD3n3iPIDwJU9AmpuHeOA+Ic8I9KfpfBv5TGqAI_": "v1oKFbQwSDO16"
}

url_base = 'https://cvnis.xidian.edu.cn/xdoj-ssm/problem/viewTextFile.do?problemId='
path_base = r"C:\Users\29787\Desktop\C++\离散数学"

# 确保目录存在
os.makedirs(path_base, exist_ok=True)

lds = tip.strip().split('\n')  # 简化写法

for exa in lds:
    url = url_base + exa
    print(f"请求: {url}")

    # 关键：传入 headers 和 cookies
    response = requests.get(url, headers=headers, cookies=cookies)

    if response.status_code == 200:
        print('  -> 状态码 200，开始保存')
        # 使用二进制模式写入，不指定 encoding
        file_path = os.path.join(path_base, exa + '.docx')
        with open(file_path, 'wb') as f:
            f.write(response.content)
        print(f'  -> 已保存: {file_path}')
    else:
        print(f'  -> 错误，状态码: {response.status_code}')