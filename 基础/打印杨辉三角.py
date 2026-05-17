import math
def fb(k):
    for i in range(0,k+1):
        print(f'{math.comb(k,i)} ',end=' ')
    print('\n')

n=input("输入层数")

for i in range(int(n)):
    fb(i)


