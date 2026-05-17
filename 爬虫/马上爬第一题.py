import requests
import time

# 完整的 cookies（从你 headers 里复制）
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

total = 0

for page in range(1, 21):
    # 注意：正确的 URL 格式
    url = f"https://mashangpa.com/api/problem-detail/3/data/?page={page}"

    resp = requests.get(url, headers=headers, cookies=cookies)

    print(f"第{page}页状态码: {resp.status_code}")

    if resp.status_code == 200:
        data = resp.json()
        # 打印返回的数据看看结构
        print(f"返回数据: {data}")

        # 根据实际返回结构提取数字
        if "current_array" in data:
            numbers = data["current_array"]
            total += sum(numbers)
            print(f"本页和: {sum(numbers)}, 累计: {total}\n")
        else:
            print(f"数据结构: {data.keys()}\n")
            break
    else:
        print(f"请求失败: {resp.text}\n")
        break

    time.sleep(0.5)

print(f"\n最终答案: {total}")