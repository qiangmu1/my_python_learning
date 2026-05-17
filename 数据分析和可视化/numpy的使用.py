import numpy as np
from pprint import pprint as pr
# raw_list=[i for i in range(10)]
# a=np.array(raw_list)
# pr(a)
# a=np.arange(20)
# pr(a)
# a=a.reshape(2,2,5)
# pr(a)
# pr(a.ndim)#维度
# pr(a.size)#元素个数
# pr(a.shape)#形状a*B*c
# pr(a.dtype)#元素个数
#
# #一些基本运算
# list=np.random.randint(3,10,(3,4))
# pr(list)
# pr(list.sum())
# pr(list.sum(axis=0))#按行求和
# pr(list.sum(axis=1))#按列求和
# pr(list.max())
# #矩阵
# ar1=np.asmatrix(list)
# pr(ar1)
#     #手动创建
# ar2=np.matrix('1 2 12 12;1 3 7 1',dtype=float)
# pr(ar2)
# pr(type(ar2))
#矩阵乘法
# mt1=np.arange(1,11).reshape(2,5)
# mt1=np.asmatrix(mt1)
# mt2 = np.arange(10, 20).reshape(5, 2)  # 修正这里，确保 mt2 的形状是 (5, 2)
# mt2 = np.asmatrix(mt2)
# print(mt1, mt2, mt1*mt2, sep='\n')
#验证是否可逆
arr=np.random.randint(1,10,(5,5))
import numpy.linalg as lg
a=np.asmatrix(arr)
pr(a)
b=lg.inv(a)

pr(b)
pr(a*b)
eig_value,eig_vector=lg.eig(a)
pr(eig_value)
pr(eig_vector)
