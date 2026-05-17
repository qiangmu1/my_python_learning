f=open( "C:/Users/29787/Desktop/山鬼.txt",'r',encoding='utf-8')

#计算共多少行
k=0
t=True
while t==True:
    k=k+1
    h=f.readline()
    print(h)
    if len(h)==0:
        t=False

print(str(k-1))
f.close()



