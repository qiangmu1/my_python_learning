import threading
import requests
import os

from numpy.ma.core import append

lock=threading.Lock()
sem=threading.Semaphore(200)
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
def fb(i1,j):
    with sem:
#表示集数，j表示ts序号
        ts_str=f"{j:07d}"
        ts_title=f"{i1:02d}"
        save_folder=f"C:/Users/29787/Desktop/延禧攻略/{ts_title}"
        os.makedirs(save_folder,exist_ok=True)
        re1=requests.get(f"https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC{ts_title}%E9%9B%86/{ts_str}.ts",headers=headers,timeout=10)
        if re1.ok:
            print("获取成功")
            with lock:
                with open(F"{save_folder}/{ts_str}.ts",'wb') as f:
                    f.write(re1.content)
        else:
            with lock:
                print("失败！")
download_list=[]
for i in range(1,70):
    for j in range(1,800):
        t=threading.Thread(target=fb,args=(i,j))
        t.start()



















