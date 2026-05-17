
from tqdm import tqdm
import threading
from requests import*
#准备headers Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
lock=threading.Lock()
sem=threading.Semaphore(100)
#链接标准https://xcyy001.com/addons/dplayer/?url=https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC01%E9%9B%86/index.m3u8

def download(i):
    episode_list=[None]*700
    def reget(url1, i1):
        re = get(url1)
        if re.ok:
            episode_list[i1] = get(url1,headers=headers).content
        else:
            pass
    with sem:
        #i表示第几集
        #https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC01%E9%9B%86/0000000.ts第一集了
        #https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC08%E9%9B%86/0000000.ts
        #找到规律
        #我们先试着爬去一集
        with lock:
            with open(F"C:/Users/29787/Desktop/延禧攻略/第{i}集.mp3",'ab') as f:
                thread=[]
                #我们生成一个元组组成列表

                for j in range(0,700):
                    episode=F"{j:07d}"
                    jishu=f"{i:02}"
                    url=f'https://c1.rrcdnbf3.com/video/yanxigonglue/%E7%AC%AC{jishu}%E9%9B%86/{episode}.ts'
                    t=threading.Thread(target=lambda url1=url,i1=i:reget(url1,i1))
                    thread.append(t)
                    t.start()
                for l in tqdm(thread):
                    l.join()
                for data in episode_list:
                    if data:
                        f.write(data)
download(1)








