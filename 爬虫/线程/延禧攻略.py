from tqdm import tqdm
import threading
from requests import get

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}


# 我们只用一个简单的列表来存数据，不用复杂的锁了
def download(i):
    # 1. 准备一个空盒子（列表），用来装下载好的视频碎片
    episode_list = [None] * 700  # 假设有700个碎片，先占好位置

    # 2. 定义下载任务：把下载好的内容放进盒子对应的位置里
    def reget(url1, j):
        try:
            re = get(url1, headers=headers, timeout=5)
            if re.ok:
                episode_list[j] = re.content  # 关键：放在第 j 号位置
        except:
            pass  # 下载失败就跳过，不影响其他

    print(f"正在下载第 {i} 集...")
    threads = []
    # 3. 开启多线程下载（把碎片放进盒子）
    for j in range(0, 700):
        jishu = f"{i:02}"
        url = f'https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC{jishu}%E9%9B%86/{j:07d}.ts'
        t = threading.Thread(target=reget, args=(url, j))
        threads.append(t)
        t.start()

    # 4. 等待所有线程下载完毕（盒子装满）
    for t in threads:
        t.join()

    # 5. 全部下载完成后，统一写入文件（此时顺序绝对正确）
    with open(f"C:/Users/29787/Desktop/延禧攻略/第{i}集.ts", 'wb') as f:
        for data in episode_list:
            if data:  # 如果这个位置有数据
                f.write(data)
    print(f"第 {i} 集下载完成！")


# 运行：下载第1集
download(1)