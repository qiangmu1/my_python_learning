import hashlib
import time
import requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

cookies = {
    "^Hm_lvt_0d2227abf9548feda3b9cb6fddee26c0": "1777183559",
    "HMACCOUNT": "AB717E196184E1A2",
    "sessionid": "r0wcg1fu6tjxar5sxxwygepyhq454r5q",
    "Hm_lpvt_0d2227abf9548feda3b9cb6fddee26c0": "1777183645^"
}

# ---------------------------
# 1. 签名 & 解密函数
# ---------------------------
def md5_sign(timestamp: int) -> str:
    """生成签名，对应 window.xxoo('sssssbbbbb' + timestamp)"""
    data = f"sssssbbbbb{timestamp}".encode()
    return hashlib.md5(data).hexdigest()

def aes_decrypt(hex_ciphertext: str) -> str:
    """
    AES-CBC解密，对应 xxxxoooo(encryptedHex)
    密钥: b"xxxxxxxxoooooooo"
    IV:   b"0123456789ABCDEF"
    """
    key = b"xxxxxxxxoooooooo"
    iv = b"0123456789ABCDEF"
    ciphertext = bytes.fromhex(hex_ciphertext)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext_padded = cipher.decrypt(ciphertext)
    plaintext = unpad(plaintext_padded, AES.block_size)
    return plaintext.decode('utf-8')

# ---------------------------
# 2. 请求数据主函数
# ---------------------------
def fetch_problem_data(problem_id: str, page: int = 1):
    """自动生成时间戳 + 签名，请求并解密数据"""
    # 动态生成时间戳和签名
    timestamp = int(round(time.time() * 1000))   # 修正点：使用 time.time()
    sign = md5_sign(timestamp)

    # 请求头（只需携带 s 和 tt，其他可保持简洁）
    headers = {
        "s": sign,
        "tt": str(timestamp),
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": f"https://mashangpa.com/problem-detail/{problem_id}/",
    }


    params = {"page": page}
    url = f"https://mashangpa.com/api/problem-detail/{problem_id}/data/"

    response = requests.get(url, headers=headers, params=params,cookies=cookies)

    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        return None

    resp_json = response.json()
    encrypted_hex = resp_json.get("t")
    if not encrypted_hex:
        print("响应中没有 t 字段")
        print(resp_json)
        return None

    # 解密 t 字段
    decrypted_str = aes_decrypt(encrypted_hex)
    return decrypted_str

# ---------------------------
# 3. 调用示例
# ---------------------------
import json
if __name__ == "__main__":
    problem_id = "6"
    sum1=0
    for i in range(1, 21):
        result_str = fetch_problem_data(problem_id, page=i)  # 获取加密后的字符串
        if result_str:
            data = json.loads(result_str)  # 解析为字典
            # 输出可读的中文（仅打印，不覆盖 data）
            print("解密后的数据：")
            print(json.dumps(data, indent=2, ensure_ascii=False)) # 这里直接使用 data["current_array"] 求和
            sum1 += sum(data["current_array"])  # 假设数组元素是数字
            time.sleep(0.2)
        else:
            print("获取数据失败")
    print(sum1)