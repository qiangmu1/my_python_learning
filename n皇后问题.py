import matplotlib.pyplot
import pylab
import time
n=int(input("请输入行数"))
#我们构造全排列
#呢格局叫什么来着
def fb(i):
    #对于i-1的排列方式，我们有如下方式递推，插入从0到最后一个的位置
    if i==1:
        return [[1]]  # 仅修改：返回二维列表，而非一维
    num_rank_list=[]
    for i1 in fb(i-1):
        # 仅新增：复制原列表，避免原地修改破坏数据
        temp = i1.copy()
        for j in range(0,len(temp)+1):
            # 仅修改：每次插入前重新复制，避免复用已修改的列表
            new_temp = temp.copy()
            new_temp.insert(j,i)
            num_rank_list.append(new_temp)
    return num_rank_list
#现在我们得到所有的排列逐一排除
#创建结果列表
result=[]
for i in fb(n):
    #已知不可能出现同行同列的情况，只需排除对角即可
    #对角有两种情况一是出现纵横列标差一定，一是和一定我们创建两个列表，用集合解决
    he=[]
    cha=[]
    for j,k in enumerate(i):
        he.append(j+k)
        cha.append(j-k)
    he1=set(he)
    cha1=set(cha)
    if len(he1)==len(he) and len(cha1) == len(cha):
        result.append(i)
#我们分别用几组折线图画出
for i in result:
    pylab.plot(range(1,n+1),i)
    pylab.figure(figsize=(80,20),dpi=80)
    pylab.show()
    print(i)
    if input("您是否满意并收集，请回答是或不是")=='是':
         pylab.savefig(f"C:/Users/29787Desktop/延禧攻略/折线图{i}.svg")
    time.sleep(5)
    pylab.close()




