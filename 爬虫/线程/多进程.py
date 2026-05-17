import multiprocessing
import time

# 定义子进程要执行的函数（配角戏份）
def process(index):
    time.sleep(index)
    print(f'Process: {index}')

# 主角专属戏份：只有直接运行这个脚本才会执行
if __name__ == '__main__':
    # 创建5个子进程
    for i in range(5):
        p = multiprocessing.Process(target=process, args=(i,))
        p.start()
    print('Process Ended')





