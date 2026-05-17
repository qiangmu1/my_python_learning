import os.path

for i in range(40):
    #"C:\Users/29787/Desktop/诗经/文件1.txt"
    path=f"C:/Users/29787/Desktop/诗经/文件{i}.txt"
    if os.path.exists(path):
        with open(path,"r",encoding="utf-8") as f:
            str1=f.read()
        with open(path,"w",encoding="gbk",errors="replace") as f:
            f.write(str1)
        print(f"文件{path}成功转换")